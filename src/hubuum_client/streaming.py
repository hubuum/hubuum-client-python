"""Secret-safe wrappers for streamed Hubuum responses."""

from __future__ import annotations

import base64
import hashlib
import re
from collections.abc import AsyncIterator, Iterator, Mapping
from dataclasses import dataclass, field
from http import HTTPStatus
from typing import Generic, TypeVar
from uuid import UUID

import httpx
from pydantic import TypeAdapter

from ._transport import _ServerEventDecoder, stream_read_error
from .errors import ArtifactIntegrityError
from .models import ServerEvent

T = TypeVar("T")


class ResponseStream:
    """A synchronous response body consumed inside ``Client.stream()``."""

    __slots__ = ("_response",)

    def __init__(self, response: httpx.Response) -> None:
        self._response = response

    @property
    def status_code(self) -> int:
        return self._response.status_code

    @property
    def headers(self) -> Mapping[str, str]:
        return self._response.headers

    def iter_bytes(self) -> Iterator[bytes]:
        try:
            yield from self._response.iter_bytes()
        except httpx.HTTPError:
            failure = stream_read_error(self._response)
        else:
            return
        raise failure

    def iter_text(self) -> Iterator[str]:
        return self._response.iter_text()

    def iter_lines(self) -> Iterator[str]:
        return self._response.iter_lines()


class AsyncResponseStream:
    """An asynchronous response body consumed inside ``AsyncClient.stream()``."""

    __slots__ = ("_response",)

    def __init__(self, response: httpx.Response) -> None:
        self._response = response

    @property
    def status_code(self) -> int:
        return self._response.status_code

    @property
    def headers(self) -> Mapping[str, str]:
        return self._response.headers

    async def iter_bytes(self) -> AsyncIterator[bytes]:
        try:
            async for chunk in self._response.aiter_bytes():
                yield chunk
        except httpx.HTTPError:
            failure = stream_read_error(self._response)
        else:
            return
        raise failure

    def iter_text(self) -> AsyncIterator[str]:
        return self._response.aiter_text()

    def iter_lines(self) -> AsyncIterator[str]:
        return self._response.aiter_lines()


class TypedResponseStream(ResponseStream, Generic[T]):
    """A response stream whose ``events()`` validates each named SSE payload."""

    __slots__ = ("_adapters",)

    def __init__(self, stream: ResponseStream, adapters: Mapping[str, TypeAdapter[T]]) -> None:
        super().__init__(stream._response)
        self._adapters = adapters

    def events(self) -> Iterator[ServerEvent[T]]:
        decoder = _ServerEventDecoder(self._response, self._adapters)
        for line in self.iter_lines():
            event = decoder.feed(line)
            if event is not None:
                yield event


class AsyncTypedResponseStream(AsyncResponseStream, Generic[T]):
    """Asynchronous typed SSE events, with the same framing and validation."""

    __slots__ = ("_adapters",)

    def __init__(self, stream: AsyncResponseStream, adapters: Mapping[str, TypeAdapter[T]]) -> None:
        super().__init__(stream._response)
        self._adapters = adapters

    async def events(self) -> AsyncIterator[ServerEvent[T]]:
        decoder = _ServerEventDecoder(self._response, self._adapters)
        async for line in self.iter_lines():
            event = decoder.feed(line)
            if event is not None:
                yield event


@dataclass(frozen=True, slots=True)
class ArtifactDownload:
    """Returned only after EOF and every advertised check. SHA-256 is hexadecimal."""

    task_id: int
    byte_count: int
    content_length: int | None
    verified_sha256: str | None
    task_identity: UUID | None = field(default=None, repr=False)


def _digest(value: str, pattern: str) -> bytes:
    match = re.fullmatch(pattern, value)
    if match is None:
        raise ArtifactIntegrityError("Invalid artifact digest header")
    try:
        raw = base64.b64decode(match[1], validate=True)
    except ValueError:
        raise ArtifactIntegrityError("Invalid artifact digest encoding") from None
    if len(raw) != hashlib.sha256().digest_size:
        raise ArtifactIntegrityError("Invalid SHA-256 length")
    if base64.b64encode(raw).decode("ascii") != match[1]:
        raise ArtifactIntegrityError("Noncanonical artifact digest encoding")
    return raw


class _ArtifactVerifier:
    def __init__(self, status: int, headers: Mapping[str, str], *, require_digest: bool) -> None:
        if (
            status != HTTPStatus.OK
            or "content-range" in headers
            or headers.get("content-encoding", "identity").lower() != "identity"
        ):
            raise ArtifactIntegrityError("Expected a complete identity-encoded response")
        length = headers.get("content-length")
        if length is not None and not re.fullmatch(r"[0-9]{1,20}", length):
            raise ArtifactIntegrityError("Invalid artifact length")
        self.length = int(length) if length is not None else None
        self.size = 0
        modern = headers.get("content-digest")
        legacy = headers.get("digest")
        current = _digest(modern, r"sha-256=:(.+):") if modern is not None else None
        previous = _digest(legacy, r"sha-256=(.+)") if legacy is not None else None
        if current and previous and current != previous:
            raise ArtifactIntegrityError("Conflicting artifact digest headers")
        self.expected = current or previous
        if (hex_digest := headers.get("x-hubuum-backup-sha256")) is not None:
            if not re.fullmatch(r"[a-fA-F0-9]{64}", hex_digest):
                raise ArtifactIntegrityError("Invalid backup SHA-256")
            backup = bytes.fromhex(hex_digest)
            if self.expected is not None and self.expected != backup:
                raise ArtifactIntegrityError("Conflicting backup SHA-256")
            self.expected = backup
        if require_digest and self.expected is None:
            raise ArtifactIntegrityError("Missing artifact digest")
        self.hasher = hashlib.sha256()

    def update(self, chunk: bytes) -> None:
        self.size += len(chunk)
        if self.length is not None and self.size > self.length:
            raise ArtifactIntegrityError("Download exceeds Content-Length")
        if self.expected is not None:
            self.hasher.update(chunk)

    def finish(self, task_id: int, task_identity: UUID | None = None) -> ArtifactDownload:
        if self.length is not None and self.length != self.size:
            raise ArtifactIntegrityError("Truncated artifact")
        if self.expected is not None and self.expected != self.hasher.digest():
            raise ArtifactIntegrityError("Artifact SHA-256 mismatch")
        return ArtifactDownload(
            task_id,
            self.size,
            self.length,
            self.expected.hex() if self.expected else None,
            task_identity,
        )
