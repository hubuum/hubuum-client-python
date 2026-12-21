from __future__ import annotations

import asyncio
import base64
import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import UUID

import httpx
import pytest
from test_workflow_services import record, resolve

from hubuum_client import (
    APIError,
    ArtifactIntegrityError,
    AsyncClient,
    Client,
    ClientOptions,
    ConfigurationError,
    ExportRequest,
    ExportScope,
    ExportScopeKind,
    ImportGraph,
    ImportRequest,
    LifecycleAvailability,
    NotFoundError,
    RemoteTargetInvokeRequest,
    TaskIdentityError,
    TaskKind,
    TaskOutputDiscoveryState,
    TaskQuery,
    TaskStatus,
    TaskTimeoutError,
    TaskUnsuccessfulError,
    TransportError,
    WorkloadReason,
    services,
)

FIXTURES = Path(__file__).parents[1] / "fixtures"
WIRE = json.loads((FIXTURES / "workload.json").read_text())
RECEIPTS = json.loads((FIXTURES / "task_submission_outcomes.json").read_text())
IDENTITY = UUID(WIRE["waiting"]["task_identity"])
IDENTITY_HEADER = "X-Hubuum-Expected-Task-Identity"
GUARDED = {**WIRE["capabilities"], "task_identity_precondition": "available"}


@pytest.fixture(params=[Client, AsyncClient])
def mode(request: pytest.FixtureRequest) -> Any:
    return request.param


async def test_discovery_and_wait_timeout(mode: Any) -> None:
    def handle(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        if request.url.path == "/api/v1/config/lifecycle":
            return httpx.Response(200, json=WIRE["capabilities"])
        if request.url.path == "/api/v1/tasks":
            assert request.url.params["task_identity"] == str(IDENTITY)
            return httpx.Response(200, json=[WIRE["waiting"]])
        assert request.url.path == "/api/v1/tasks/42"
        return httpx.Response(200, json=WIRE["waiting"])

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        config = await resolve(client.tasks.lifecycle_capabilities())
        assert config.history_management is None
        assert config.archive_queries.predicate is LifecycleAvailability.UNKNOWN
        with pytest.raises(TaskTimeoutError) as caught:
            await resolve(client.tasks.wait(42, timeout_seconds=0))
        assert caught.value.task_id == 42
        assert caught.value.task_identity == IDENTITY
    finally:
        await resolve(client.close())
    fresh = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        (task,) = await resolve(fresh.tasks.list(TaskQuery(task_identity=IDENTITY)))
        assert task.progress.known_total is None
        assert task.progress.observation.wait_reason == "future_reason"
        assert not task.status.terminal
    finally:
        await resolve(fresh.close())


@pytest.mark.parametrize("case", list(RECEIPTS))
async def test_receipt_never_replayed(mode: Any, case: str) -> None:
    fixture = RECEIPTS[case]
    calls = []

    def handle(request: httpx.Request) -> httpx.Response:
        calls.append(request.headers["idempotency-key"])
        return httpx.Response(fixture["status"], json=fixture["body"])

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        with pytest.raises(APIError) as error:
            await resolve(client.backups.submit(idempotency_key="same"))
        assert calls == ["same"]
        assert error.value.workload_reason == WorkloadReason(fixture["body"]["reason"])
        receipt = error.value.expired_task_receipt
        if case == "expired_details":
            assert receipt is not None
            assert receipt.task_identity == IDENTITY
            assert receipt.expires_at is None
        else:
            assert receipt is None
    finally:
        await resolve(client.close())


@pytest.mark.parametrize("status", [429, 503])
async def test_admission_metadata(mode: Any, status: int) -> None:
    reason = "api_capacity_principal" if status == 429 else "api_capacity_reconciliation_required"

    def handle(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            status,
            json={**WIRE["capacity"], "reason": reason},
            headers={"x-request-id": "req", "x-correlation-id": "work", "retry-after": "17"},
        )

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        with pytest.raises(APIError) as error:
            await resolve(client.tasks.get(42))
        assert error.value.workload_reason is WorkloadReason(reason)
        assert error.value.retryable is True
        assert error.value.retry_after == 17
        assert error.value.correlation_id == "work"
        assert error.value.request_id == "req"
    finally:
        await resolve(client.close())


class Chunks(httpx.SyncByteStream, httpx.AsyncByteStream):
    def __init__(self, count: int) -> None:
        self.closed = False
        self.count = count
        self.written = 0
        self.chunk = b"x" * 65536

    def close(self) -> None:
        self.closed = True

    async def aclose(self) -> None:
        self.close()

    def __iter__(self) -> Any:
        for i in range(self.count):
            assert self.written == i
            yield self.chunk

    async def __aiter__(self) -> Any:
        for chunk in self:
            yield chunk


@pytest.mark.parametrize("count", [0, 65])
@pytest.mark.parametrize("resource", ["backups", "exports"])
@pytest.mark.parametrize("submit", [False, True])
async def test_download_backpressure(mode: Any, resource: str, count: int, submit: bool) -> None:
    body = Chunks(count)
    sha = hashlib.sha256()
    for _ in range(count):
        sha.update(body.chunk)
    encoded = base64.b64encode(sha.digest()).decode()

    calls = []
    task = {**WIRE["waiting"], "kind": resource.removesuffix("s")}

    def handle(request: httpx.Request) -> httpx.Response:
        calls.append(request.url.path)
        if request.method == "POST":
            assert request.headers["idempotency-key"] == "once"
            return httpx.Response(202, json=task)
        if request.url.path == "/api/v1/tasks/42":
            return httpx.Response(200, json={**task, "status": "succeeded"})
        if request.url.path == "/api/v1/config/lifecycle":
            return httpx.Response(200, json=GUARDED)
        assert request.url.path == f"/api/v1/{resource}/42/output"
        assert request.headers.get(IDENTITY_HEADER) == (str(IDENTITY) if submit else None)
        assert request.headers["accept-encoding"] == "identity"
        headers = {"content-digest": f"sha-256=:{encoded}:", "content-length": str(count * 65536)}
        if resource == "backups":
            headers.update(
                {"digest": f"sha-256={encoded}", "x-hubuum-backup-sha256": sha.hexdigest()}
            )
        return httpx.Response(200, stream=body, headers=headers)

    def write(data: bytes) -> int:
        body.written += 1
        return len(data)

    async def async_write(data: bytes) -> int:
        await asyncio.sleep(0)
        return write(data)

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        sink = write if mode is Client else async_write
        if submit:
            if resource == "backups":
                operation = client.backups.run_to(sink, idempotency_key="once")
            else:
                payload = ExportRequest(scope=ExportScope(kind=ExportScopeKind.COLLECTIONS))
                operation = client.exports.run_to(payload, sink, idempotency_key="once")
        else:
            operation = getattr(client, resource).download_to(42, sink)
        result = await resolve(operation)
        expected = (
            [f"/api/v1/{resource}", "/api/v1/tasks/42", "/api/v1/config/lifecycle"]
            if submit
            else []
        )
        assert calls == [*expected, f"/api/v1/{resource}/42/output"]
        assert result.task_identity == (IDENTITY if submit else None)
        assert body.closed
        assert result.byte_count == count * 65536
        assert result.verified_sha256 == sha.hexdigest()
        assert result.task_id == 42
    finally:
        await resolve(client.close())


@pytest.mark.parametrize(
    ("status", "headers", "failure"),
    [
        (
            200,
            {"content-digest": "sha-256=:47DEQpj8HBSa+/TImW+5JCeuQeRkm5NMpJWZG3hSuFU=:"},
            ArtifactIntegrityError,
        ),
        (200, {"content-length": "2"}, ArtifactIntegrityError),
        (200, {"content-length": "0"}, ArtifactIntegrityError),
        (200, {"digest": "sha-256=!!!"}, ArtifactIntegrityError),
        # Invalid pad bits decode to the same SHA-256 as the correct ...SIE= for b"x".
        (
            200,
            {"content-digest": "sha-256=:LXEWQrcmsEQBYnyp+6wy9chTD7GQPMTbAiWHF5IaSIF=:"},
            ArtifactIntegrityError,
        ),
        (
            200,
            {
                "content-digest": "sha-256=:LXEWQrcmsEQBYnyp+6wy9chTD7GQPMTbAiWHF5IaSIE=:",
                "x-hubuum-backup-sha256": "0" * 64,
            },
            ArtifactIntegrityError,
        ),
        (200, {"content-encoding": "identity", "content-digest": "bad"}, ArtifactIntegrityError),
        (206, {}, ArtifactIntegrityError),
        (410, {}, APIError),
        (403, {}, APIError),
    ],
)
async def test_no_download_success_on_failure(
    mode: Any, status: int, headers: dict[str, str], failure: type[Exception]
) -> None:
    def handle(request: httpx.Request) -> httpx.Response:
        return httpx.Response(status, headers=headers, content=b"x")

    async def write(data: bytes) -> int:
        return len(data)

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        with pytest.raises(failure):
            await resolve(client.exports.download_to(42, len if mode is Client else write))
    finally:
        await resolve(client.close())


async def test_archive_discovery_retains_uuid_and_result_window(mode: Any) -> None:
    output = f"/api/v1/archive-queries/{IDENTITY}/output"

    def handle(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/api/v1/tasks"
        assert dict(request.url.params) == {
            "task_identity": str(IDENTITY),
            "kind": "archive_query",
            "status": "succeeded",
            "collection_id": "7",
            "output_state": "available",
            "acknowledged": "true",
        }
        task = {
            **WIRE["waiting"],
            "id": 91,
            "status": "succeeded",
            "acknowledged": True,
            "progress": {
                **WIRE["waiting"]["progress"],
                "observation": {"phase": "finished", "updated_at": "2026-12-01T09:01:00Z"},
            },
            "links": {
                "task": "/api/v1/tasks/91",
                "events": "/api/v1/tasks/91/events",
                "archive_output": output,
            },
            "archive_result": {"state": "available", "expires_at": "2026-12-04T09:01:00Z"},
        }
        return httpx.Response(200, json=[task])

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        query = TaskQuery(
            task_identity=IDENTITY,
            kind=(TaskKind.ARCHIVE_QUERY,),
            status=(TaskStatus.SUCCEEDED,),
            collection_id=7,
            output_state=TaskOutputDiscoveryState.AVAILABLE,
            acknowledged=True,
        )
        (task,) = await resolve(client.tasks.list(query))
        assert task.id == 91
        assert task.task_identity == IDENTITY
        assert task.links.archive_output == output
        assert task.archive_result.expires_at > task.execution_deadline_at
        assert task.acknowledged is True
    finally:
        await resolve(client.close())


@pytest.mark.parametrize("workflow", ["template", "remote"])
async def test_unverifiable_legacy_submission_keeps_key_and_body(mode: Any, workflow: str) -> None:
    calls: list[tuple[str, str, bytes]] = []

    def handle(request: httpx.Request) -> httpx.Response:
        calls.append((request.url.path, request.headers["idempotency-key"], request.content))
        return httpx.Response(
            409, json={"error": "Conflict", "reason": "legacy_request_unverifiable"}
        )

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))

    def run() -> Any:
        if workflow == "template":
            return client.export_templates.run(11, idempotency_key="same")
        payload = RemoteTargetInvokeRequest.model_validate(record("RemoteTargetInvokeRequest"))
        return client.remote_targets.run(11, payload, idempotency_key="same")

    try:
        for _ in range(2):
            with pytest.raises(APIError) as error:
                await resolve(run())
            assert error.value.workload_reason is WorkloadReason.LEGACY_REQUEST_UNVERIFIABLE
            assert error.value.expired_task_receipt is None
        assert len(calls) == 2
        assert calls[0] == calls[1]
        assert calls[0][1] == "same"
    finally:
        await resolve(client.close())


@pytest.mark.parametrize(
    ("status", "reason", "retryable", "recognized"),
    [
        (413, "api_capacity_input_bytes", False, True),
        (413, "api_capacity_candidates", False, True),
        (413, "api_capacity_source_bytes", False, True),
        (413, "api_capacity_output_bytes", False, True),
        (422, "api_capacity_deadline_exceeded", False, True),
        (429, "task_capacity_cumulative_work", None, True),
        (429, "task_capacity_resident_bytes", None, True),
        (503, "task_capacity_reconciliation_required", None, True),
        (503, "task_capacity_identity_unavailable", None, True),
        (429, "future_limit", None, False),
        (503, "api_capacity_principal", None, False),
        (409, "task_details_expired", None, False),
    ],
)
async def test_workload_status_and_reason(
    mode: Any, status: int, reason: str, retryable: bool | None, recognized: bool
) -> None:
    def handle(request: httpx.Request) -> httpx.Response:
        body: dict[str, Any] = {"reason": reason}
        if retryable is not None:
            body["retryable"] = retryable
        return httpx.Response(status, json=body)

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        with pytest.raises(APIError) as error:
            await resolve(client.tasks.get(42))
        assert error.value.reason == reason
        assert error.value.workload_reason is (WorkloadReason(reason) if recognized else None)
        assert error.value.retryable is retryable
        assert error.value.retry_after is None
    finally:
        await resolve(client.close())


async def test_disconnect_after_submission_retains_reference(mode: Any) -> None:
    def handle(request: httpx.Request) -> httpx.Response:
        if request.method == "POST":
            return httpx.Response(
                202, json={**WIRE["waiting"], "kind": "backup", "status": "queued"}
            )
        assert request.url.path == "/api/v1/tasks/42"
        raise httpx.ReadError("offline", request=request)

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        with pytest.raises(TransportError) as caught:
            await resolve(client.backups.run())
        assert caught.value.task_id == 42
        assert caught.value.task_identity == IDENTITY
    finally:
        await resolve(client.close())


async def test_backup_v12_preserves_original_bytes_and_history_sections(mode: Any) -> None:
    history: dict[str, list[Any]] = {"computed_field_history": [], "export_artifacts": []}
    document = {
        "backup_version": 12,
        "created_at": "2026-12-01T09:01:00Z",
        "source_version": "0.0.27",
        "manifest": {"item_counts": {"history.export_artifacts": 0}, "exclusions": []},
        "state": {"sections": {"query_usage_declarations": []}},
        "history": {"sections": history},
    }
    wire = json.dumps(document, indent=2).encode() + b"\n"
    digest = hashlib.sha256(wire)

    def handle(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            content=wire,
            headers={"content-digest": f"sha-256=:{base64.b64encode(digest.digest()).decode()}:"},
        )

    result = bytearray()

    def write(chunk: bytes) -> int:
        result.extend(chunk)
        return len(chunk)

    async def async_write(chunk: bytes) -> int:
        return write(chunk)

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        decoded = await resolve(client.backups.output(42))
        assert decoded.backup_version == 12
        assert decoded.history.sections == history
        receipt = await resolve(
            client.backups.download_to(42, write if mode is Client else async_write)
        )
        assert receipt.verified_sha256 == digest.hexdigest()
        assert result == wire
    finally:
        await resolve(client.close())


@pytest.mark.parametrize("status", [200, 410])
async def test_interrupted_download_closes_response_and_discards_request(
    mode: Any, status: int
) -> None:
    class BrokenBody(Chunks):
        def __iter__(self) -> Any:
            yield from super().__iter__()
            raise httpx.ReadError("read failed with bearer-secret")

    body = BrokenBody(1)
    calls = 0

    def handle(request: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        return httpx.Response(status, stream=body)

    async def write(chunk: bytes) -> int:
        return len(chunk)

    client = mode(
        "https://hubuum.test", token="bearer-secret", transport=httpx.MockTransport(handle)
    )
    try:
        with pytest.raises(TransportError) as caught:
            await resolve(client.exports.download_to(42, len if mode is Client else write))
        assert "bearer-secret" not in repr(caught.value)
        assert caught.value.__context__ is None
        assert body.closed
        assert calls == 1
    finally:
        await resolve(client.close())


@pytest.mark.parametrize(
    "changed",
    [
        {"task_identity": None},
        {"task_identity": "00000000-0000-4000-8000-000000000002"},
        {"id": 43},
    ],
)
async def test_wait_refuses_reused_task_id(mode: Any, changed: dict[str, Any]) -> None:
    calls = 0

    def handle(request: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        if calls == 1:
            return httpx.Response(200, json=WIRE["waiting"])
        return httpx.Response(200, json={**WIRE["waiting"], "status": "succeeded", **changed})

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        with pytest.raises(TaskIdentityError) as caught:
            await resolve(client.tasks.wait(42, poll_interval=0.001))
        assert caught.value.task_id == 42
        assert caught.value.task_identity == IDENTITY
        assert calls == 2
    finally:
        await resolve(client.close())


@pytest.mark.parametrize(
    "partial",
    [{"task_discovery": "available"}, {"archive_queries": {"exact_version": "available"}}],
)
async def test_partial_discovery_preserves_known_capabilities(
    mode: Any, partial: dict[str, Any]
) -> None:
    def handle(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                **partial,
                "history_management": {"list_policies": "available", "run_hot_expiry": "future"},
            },
        )

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        caps = await resolve(client.tasks.lifecycle_capabilities())
        assert caps.task_discovery == partial.get("task_discovery", "unknown")
        assert caps.archive_queries.exact_version == partial.get("archive_queries", {}).get(
            "exact_version", "unknown"
        )
        assert caps.archive_queries.as_of is LifecycleAvailability.UNKNOWN
        assert caps.history_management.list_policies is LifecycleAvailability.AVAILABLE
        assert caps.history_management.run_hot_expiry is LifecycleAvailability.UNKNOWN
        assert caps.history_management.max_preview_rows is None
    finally:
        await resolve(client.close())


@pytest.mark.parametrize("resource", ["backups", "exports"])
async def test_short_write_aborts_download(mode: Any, resource: str) -> None:
    body = Chunks(2)

    def handle(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, stream=body, headers={"x-hubuum-backup-sha256": "0" * 64})

    def write(data: bytes) -> int:
        return len(data) - 1

    async def async_write(data: bytes) -> int:
        return write(data)

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        with pytest.raises(OSError, match="complete chunk"):
            await resolve(
                getattr(client, resource).download_to(42, write if mode is Client else async_write)
            )
        assert body.closed
    finally:
        await resolve(client.close())


async def test_cancelling_async_sink_closes_download() -> None:
    body = Chunks(2)

    def handle(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, stream=body)

    async def write(data: bytes) -> int:
        raise asyncio.CancelledError

    async with AsyncClient("https://hubuum.test", transport=httpx.MockTransport(handle)) as client:
        with pytest.raises(asyncio.CancelledError):
            await client.exports.download_to(42, write)
        assert body.closed


@pytest.mark.parametrize("lookup", ["get", "wait"])
async def test_resume_by_uuid_reuses_terminal_discovery(mode: Any, lookup: str) -> None:
    calls = []

    def handle(request: httpx.Request) -> httpx.Response:
        calls.append(request.url.path)
        assert dict(request.url.params) == {
            "task_identity": str(IDENTITY),
            "include_total": "false",
            "limit": "1",
        }
        terminal = {
            **WIRE["waiting"],
            "id": 92,
            "status": "succeeded",
            "started_at": "2026-12-01T10:00:00+01:00",
        }
        return httpx.Response(200, json=[terminal])

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        task = await resolve(getattr(client.tasks, lookup)(IDENTITY))
        assert task.id == 92
        assert task.task_identity == IDENTITY
        assert task.execution_deadline_at == datetime(2026, 12, 3, 9, tzinfo=UTC)
        assert task.started_at == task.created_at
        assert task.started_at.tzinfo is UTC
        assert calls == ["/api/v1/tasks"]
    finally:
        await resolve(client.close())


@pytest.mark.parametrize(
    "rows", [[], [WIRE["waiting"], WIRE["waiting"]], [{**WIRE["waiting"], "task_identity": None}]]
)
async def test_resume_requires_one_visible_matching_identity(mode: Any, rows: list[Any]) -> None:
    def handle(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/api/v1/tasks"
        return httpx.Response(200, json=rows)

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        with pytest.raises(TaskIdentityError) as caught:
            await resolve(client.tasks.wait(IDENTITY))
        assert caught.value.task_id is None
        assert caught.value.task_identity == IDENTITY
    finally:
        await resolve(client.close())


async def test_resume_adapts_to_inactivity_and_caps_request_timeouts(
    mode: Any, monkeypatch: pytest.MonkeyPatch
) -> None:
    delays: list[float] = []
    waiting = WIRE["waiting"]
    progress = waiting["progress"]
    renewed = {**progress["observation"], "updated_at": "2026-12-01T09:02:00Z"}
    advanced = {**progress, "processed_items": 12}
    rows = iter(
        [
            waiting,
            {**waiting, "progress": {**progress, "observation": renewed}},
            waiting,
            {**waiting, "progress": advanced},
            {**waiting, "progress": advanced, "cancel_requested_at": "2026-12-01T09:02:03"},
            {**waiting, "status": "cancelled"},
        ]
    )

    def handle(request: httpx.Request) -> httpx.Response:
        phases = request.extensions["timeout"]
        assert phases["connect"] == 0.1
        assert 0 < phases["read"] <= 4
        if not delays:
            assert request.url.path == "/api/v1/tasks"
            return httpx.Response(200, json=[next(rows)])
        assert request.url.path == "/api/v1/tasks/42"
        return httpx.Response(200, json=next(rows))

    async def record_sleep(delay: float) -> None:
        delays.append(delay)

    monkeypatch.setattr(asyncio, "sleep", record_sleep)
    monkeypatch.setattr(services, "sleep", delays.append)
    options = ClientOptions(timeout=httpx.Timeout(None, connect=0.1))
    client = mode("https://hubuum.test", options=options, transport=httpx.MockTransport(handle))
    try:
        task = await resolve(client.tasks.wait(IDENTITY, max_poll_interval=1.5, timeout_seconds=4))
        assert task.status is TaskStatus.CANCELLED
        assert delays == pytest.approx([0.5, 1.0, 1.5, 0.5, 0.5], rel=0.1)
        assert max(delays) <= 1.5
    finally:
        await resolve(client.close())


async def test_async_resume_deadline_bounds_slow_discovery() -> None:
    async def handle(request: httpx.Request) -> httpx.Response:
        await asyncio.sleep(1)
        raise AssertionError("an expired request should have been cancelled")

    async with AsyncClient("https://hubuum.test", transport=httpx.MockTransport(handle)) as client:
        with pytest.raises(TaskTimeoutError) as caught:
            await client.tasks.wait(IDENTITY, timeout_seconds=0.05)
        assert caught.value.task_id is None
        assert caught.value.task_identity == IDENTITY


@pytest.mark.parametrize("capabilities", [None, {}, {"task_identity_precondition": "future"}])
async def test_unknown_support_prevents_guarded_mutation(mode: Any, capabilities: Any) -> None:
    def handle(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/api/v1/config/lifecycle"
        assert IDENTITY_HEADER not in request.headers
        return httpx.Response(404 if capabilities is None else 200, json=capabilities)

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        with pytest.raises(NotFoundError if capabilities is None else ConfigurationError):
            await resolve(client.tasks.cancel(42, task_identity=IDENTITY))
    finally:
        await resolve(client.close())


@pytest.mark.parametrize(
    ("operation", "path"),
    [
        ("tasks.cancel", "/api/v1/tasks/42/cancel"),
        ("tasks.acknowledge", "/api/v1/tasks/42/acknowledge"),
        ("backups.output", "/api/v1/backups/42/output"),
        ("exports.output", "/api/v1/exports/42/output"),
        ("imports.results", "/api/v1/imports/42/results"),
    ],
)
async def test_guarded_mismatch_never_falls_back(mode: Any, operation: str, path: str) -> None:
    calls: list[str] = []

    def handle(request: httpx.Request) -> httpx.Response:
        calls.append(request.url.path)
        if request.url.path == "/api/v1/config/lifecycle":
            return httpx.Response(200, json=GUARDED)
        assert request.headers[IDENTITY_HEADER] == str(IDENTITY)
        return httpx.Response(404)

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        service, method = operation.split(".")
        with pytest.raises(NotFoundError):
            await resolve(getattr(getattr(client, service), method)(42, task_identity=IDENTITY))
        assert calls == ["/api/v1/config/lifecycle", path]
    finally:
        await resolve(client.close())


@pytest.mark.parametrize("resource", ["imports", "exports", "backups", "template"])
async def test_buffered_workflows_guard_the_terminal_result(mode: Any, resource: str) -> None:
    kind = "export" if resource == "template" else resource.removesuffix("s")
    task = {**WIRE["waiting"], "kind": kind}

    def handle(request: httpx.Request) -> httpx.Response:
        if request.method == "POST":
            return httpx.Response(202, json=task)
        if request.url.path == "/api/v1/tasks/42":
            return httpx.Response(200, json={**task, "status": "succeeded"})
        if request.url.path == "/api/v1/config/lifecycle":
            return httpx.Response(200, json=GUARDED)
        suffix = "results" if kind == "import" else "output"
        assert request.url.path == f"/api/v1/{kind}s/42/{suffix}"
        assert request.headers[IDENTITY_HEADER] == str(IDENTITY)
        return httpx.Response(404)

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))

    def run() -> Any:
        if resource == "imports":
            return client.imports.run(ImportRequest(graph=ImportGraph()))
        if resource == "exports":
            payload = ExportRequest(scope=ExportScope(kind=ExportScopeKind.COLLECTIONS))
            return client.exports.run(payload)
        if resource == "template":
            return client.export_templates.run(11)
        return client.backups.run()

    try:
        with pytest.raises(NotFoundError):
            await resolve(run())
    finally:
        await resolve(client.close())


@pytest.mark.parametrize("events", [False, True])
async def test_all_pages_carry_identity(mode: Any, events: bool) -> None:
    calls: list[str] = []

    def handle(request: httpx.Request) -> httpx.Response:
        calls.append(request.url.path)
        if request.url.path == "/api/v1/config/lifecycle":
            return httpx.Response(200, json=GUARDED)
        assert request.headers[IDENTITY_HEADER] == str(IDENTITY)
        headers = {} if "cursor" in request.url.params else {"x-next-cursor": "more"}
        return httpx.Response(200, headers=headers, json=[])

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        if events:
            path = "/api/v1/tasks/42/events"
            await resolve(client.tasks.all_events(42, task_identity=IDENTITY))
        else:
            path = "/api/v1/imports/42/results"
            await resolve(client.imports.all_results(42, task_identity=IDENTITY))
        assert calls == ["/api/v1/config/lifecycle", path, path]
    finally:
        await resolve(client.close())


@pytest.mark.parametrize(
    ("scenario", "exception"),
    [
        ("failed", TaskUnsuccessfulError),
        ("digest", ArtifactIntegrityError),
        ("disconnect", TransportError),
        ("unavailable", ConfigurationError),
        ("bad_interval", ValueError),
    ],
)
async def test_run_to_never_writes_unverified_or_unavailable_output(
    mode: Any, scenario: str, exception: type[Exception]
) -> None:
    def handle(request: httpx.Request) -> httpx.Response:
        assert scenario != "bad_interval"
        if request.method == "POST":
            return httpx.Response(202, json={**WIRE["waiting"], "kind": "export"})
        if request.url.path == "/api/v1/tasks/42":
            status = "failed" if scenario == "failed" else "succeeded"
            return httpx.Response(200, json={**WIRE["waiting"], "kind": "export", "status": status})
        assert scenario != "failed"
        if request.url.path == "/api/v1/config/lifecycle":
            return httpx.Response(200, json={} if scenario == "unavailable" else GUARDED)
        assert scenario != "unavailable"
        if scenario == "disconnect":
            raise httpx.ReadError("interrupted", request=request)
        return httpx.Response(200, content=b"missing digest")

    def reject(data: bytes) -> int:
        raise AssertionError("sink called")

    async def reject_async(data: bytes) -> int:
        return reject(data)

    client = mode("https://hubuum.test", transport=httpx.MockTransport(handle))
    try:
        payload = ExportRequest(scope=ExportScope(kind=ExportScopeKind.COLLECTIONS))
        interval = 0.25 if scenario == "bad_interval" else None
        with pytest.raises(exception) as caught:
            await resolve(
                client.exports.run_to(
                    payload, reject if mode is Client else reject_async, max_poll_interval=interval
                )
            )
        if isinstance(caught.value, TransportError):
            assert caught.value.task_id == 42
            assert caught.value.task_identity == IDENTITY
    finally:
        await resolve(client.close())
