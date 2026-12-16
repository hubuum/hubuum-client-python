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
from test_workflow_services import resolve

from hubuum_client import (
    APIError,
    ArtifactIntegrityError,
    AsyncClient,
    Client,
    LifecycleAvailability,
    TaskQuery,
    TaskTimeoutError,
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
        self.count = count
        self.written = 0
        self.chunk = b"x" * 65536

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
