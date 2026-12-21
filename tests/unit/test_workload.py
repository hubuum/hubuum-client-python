from __future__ import annotations

import asyncio
import base64
import hashlib
import json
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
    LifecycleAvailability,
    RemoteTargetInvokeRequest,
    TaskIdentityError,
    TaskKind,
    TaskOutputDiscoveryState,
    TaskQuery,
    TaskStatus,
    TaskTimeoutError,
    TransportError,
    WorkloadReason,
)

FIXTURES = Path(__file__).parents[1] / "fixtures"
WIRE = json.loads((FIXTURES / "workload.json").read_text())
RECEIPTS = json.loads((FIXTURES / "task_submission_outcomes.json").read_text())
IDENTITY = UUID(WIRE["waiting"]["task_identity"])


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
async def test_download_backpressure(mode: Any, resource: str, count: int) -> None:
    body = Chunks(count)
    sha = hashlib.sha256()
    for _ in range(count):
        sha.update(body.chunk)
    encoded = base64.b64encode(sha.digest()).decode()

    def handle(request: httpx.Request) -> httpx.Response:
        assert request.url.path == f"/api/v1/{resource}/42/output"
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
        result = await resolve(
            getattr(client, resource).download_to(42, write if mode is Client else async_write)
        )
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
