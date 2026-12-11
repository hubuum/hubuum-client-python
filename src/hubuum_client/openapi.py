"""Complete operation-ID interface for the pinned Hubuum OpenAPI contract."""

from __future__ import annotations

import re
from collections.abc import AsyncIterator, Iterator, Mapping
from contextlib import asynccontextmanager, contextmanager
from typing import TYPE_CHECKING, Any, TypeAlias, cast
from urllib.parse import quote

import httpx
from pydantic import BaseModel, JsonValue

from ._operations import (
    CAPABILITY_OPERATION_IDS,
    OPERATIONS,
    OPTIONAL_BEARER_OPERATION_IDS,
    PUBLIC_OPERATION_IDS,
    REDIRECT_OPERATION_IDS,
    STREAMING_OPERATION_IDS,
    OperationSpec,
)
from ._transport import api_response
from .errors import DecodeError
from .models import APIResponse
from .options import OpenAPIOptions, RequestOptions
from .streaming import AsyncResponseStream, ResponseStream

if TYPE_CHECKING:
    from .async_client import AsyncClient
    from .client import Client

JsonBody: TypeAlias = BaseModel | Mapping[str, Any] | list[Any] | None
OpenAPIResult: TypeAlias = JsonValue | str | bytes | None
_PATH_PARAMETER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")


def _operation(operation_id: str) -> OperationSpec:
    try:
        return OPERATIONS[operation_id]
    except KeyError:
        raise ValueError(f"unknown Hubuum v0.0.25 operationId: {operation_id!r}") from None


def _operation_path(
    operation: OperationSpec,
    path_params: Mapping[str, str | int] | None,
) -> str:
    supplied = dict(path_params or {})
    expected = set(_PATH_PARAMETER.findall(operation.path))
    missing = expected - supplied.keys()
    extra = supplied.keys() - expected
    if missing or extra:
        details = []
        if missing:
            details.append(f"missing {sorted(missing)}")
        if extra:
            details.append(f"unexpected {sorted(extra)}")
        raise ValueError(f"invalid path_params for {operation.operation_id}: {', '.join(details)}")
    return _PATH_PARAMETER.sub(
        lambda match: quote(str(supplied[match.group(1)]), safe=""),
        operation.path,
    )


def _request_options(
    operation: OperationSpec,
    *,
    options: OpenAPIOptions,
    default_accept: str,
    base_url: str,
) -> RequestOptions:
    if options.use_bearer and operation.operation_id not in OPTIONAL_BEARER_OPERATION_IDS:
        raise ValueError("use_bearer is only supported for optional-bearer operations")
    prepared = {
        key: value
        for key, value in (options.headers or {}).items()
        if key.casefold() not in {"accept", "content-type"}
    }
    if (
        operation.method == "POST"
        and operation.path.startswith("/api/v1/auth/interactions/browser")
        and not any(key.casefold() == "origin" for key in prepared)
    ):
        prepared["Origin"] = str(httpx.URL(base_url).copy_with(raw_path=b"/")).rstrip("/")
    content_type = options.content_type or operation.request_media_type
    if content_type is not None:
        if content_type not in operation.request_media_types:
            raise ValueError(
                f"unsupported content type for {operation.operation_id}: {content_type!r}"
            )
        prepared["Content-Type"] = content_type
    prepared["Accept"] = options.accept or default_accept
    return RequestOptions(
        params=options.params,
        headers=prepared or None,
        authenticated=options.use_bearer
        or operation.operation_id not in PUBLIC_OPERATION_IDS | CAPABILITY_OPERATION_IDS,
    )


def _validate_body(operation: OperationSpec, body: JsonBody) -> None:
    if not operation.request_media_types and body is not None:
        raise ValueError(f"{operation.operation_id} does not define a request body")
    if operation.request_media_types and body is None:
        raise ValueError(f"{operation.operation_id} requires a request body")


def _decode_response(response: httpx.Response, *, accept: str | None) -> OpenAPIResult:
    if response.status_code in {204, 205} or not response.content:
        return None
    content_type = response.headers.get("content-type", "").partition(";")[0].strip().casefold()
    if content_type == "application/json" or content_type.endswith("+json"):
        try:
            return cast(JsonValue, response.json())
        except ValueError as error:
            raise DecodeError(
                response.request.method,
                str(response.request.url.copy_with(query=None, fragment=None)),
                response.status_code,
                str(error),
            ) from error
    if content_type.startswith("text/") or (accept is not None and accept.startswith("text/")):
        return response.text
    return response.content


class OpenAPIOperations:
    """Invoke every operation in Hubuum v0.0.25 by its stable OpenAPI operationId."""

    def __init__(self, client: Client) -> None:
        self._client = client

    @property
    def operation_ids(self) -> tuple[str, ...]:
        return tuple(OPERATIONS)

    def operation(self, operation_id: str) -> OperationSpec:
        return _operation(operation_id)

    def call(
        self,
        operation_id: str,
        *,
        json: JsonBody = None,
        options: OpenAPIOptions | None = None,
    ) -> OpenAPIResult:
        _validate_body(_operation(operation_id), json)
        response = self._response(operation_id, json=json, options=options)
        return _decode_response(response, accept=options.accept if options else None)

    def _response(
        self, operation_id: str, *, json: JsonBody = None, options: OpenAPIOptions | None = None
    ) -> httpx.Response:
        operation_options = options or OpenAPIOptions()
        operation = _operation(operation_id)
        if operation_id in STREAMING_OPERATION_IDS:
            raise ValueError(f"{operation_id} is streaming; use openapi.stream()")
        request_options = _request_options(
            operation,
            options=operation_options,
            default_accept="application/json",
            base_url=self._client.base_url,
        )
        if operation_options.use_bearer:
            self._client._authentication_bearer()
        return self._client._request_response(
            operation.method,
            _operation_path(operation, operation_options.path_params),
            json=json,
            options=request_options,
            accepted_statuses=frozenset({303})
            if operation_id in REDIRECT_OPERATION_IDS
            else frozenset(),
        )

    def call_response(
        self,
        operation_id: str,
        *,
        json: JsonBody = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[OpenAPIResult]:
        """Return the decoded body, status, and headers without following redirects."""
        _validate_body(_operation(operation_id), json)
        response = self._response(operation_id, json=json, options=options)
        return api_response(
            _decode_response(response, accept=options.accept if options else None), response
        )

    @contextmanager
    def stream(
        self,
        operation_id: str,
        *,
        json: JsonBody = None,
        options: OpenAPIOptions | None = None,
    ) -> Iterator[ResponseStream]:
        operation_options = options or OpenAPIOptions()
        operation = _operation(operation_id)
        if operation_id not in STREAMING_OPERATION_IDS:
            raise ValueError(f"{operation_id} is not a streaming operation")
        _validate_body(operation, json)
        with self._client.stream(
            operation.method,
            _operation_path(operation, operation_options.path_params),
            json=json,
            options=_request_options(
                operation,
                options=operation_options,
                default_accept="text/event-stream",
                base_url=self._client.base_url,
            ),
        ) as response:
            yield response


class AsyncOpenAPIOperations:
    """Asynchronous operation-ID interface for the complete v0.0.25 contract."""

    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    @property
    def operation_ids(self) -> tuple[str, ...]:
        return tuple(OPERATIONS)

    def operation(self, operation_id: str) -> OperationSpec:
        return _operation(operation_id)

    async def call(
        self,
        operation_id: str,
        *,
        json: JsonBody = None,
        options: OpenAPIOptions | None = None,
    ) -> OpenAPIResult:
        _validate_body(_operation(operation_id), json)
        response = await self._response(operation_id, json=json, options=options)
        return _decode_response(response, accept=options.accept if options else None)

    async def _response(
        self, operation_id: str, *, json: JsonBody = None, options: OpenAPIOptions | None = None
    ) -> httpx.Response:
        operation_options = options or OpenAPIOptions()
        operation = _operation(operation_id)
        if operation_id in STREAMING_OPERATION_IDS:
            raise ValueError(f"{operation_id} is streaming; use openapi.stream()")
        request_options = _request_options(
            operation,
            options=operation_options,
            default_accept="application/json",
            base_url=self._client.base_url,
        )
        if operation_options.use_bearer:
            await self._client._authentication_bearer()
        return await self._client._request_response(
            operation.method,
            _operation_path(operation, operation_options.path_params),
            json=json,
            options=request_options,
            accepted_statuses=frozenset({303})
            if operation_id in REDIRECT_OPERATION_IDS
            else frozenset(),
        )

    async def call_response(
        self,
        operation_id: str,
        *,
        json: JsonBody = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[OpenAPIResult]:
        """Return the decoded body, status, and headers without following redirects."""
        _validate_body(_operation(operation_id), json)
        response = await self._response(operation_id, json=json, options=options)
        return api_response(
            _decode_response(response, accept=options.accept if options else None), response
        )

    @asynccontextmanager
    async def stream(
        self,
        operation_id: str,
        *,
        json: JsonBody = None,
        options: OpenAPIOptions | None = None,
    ) -> AsyncIterator[AsyncResponseStream]:
        operation_options = options or OpenAPIOptions()
        operation = _operation(operation_id)
        if operation_id not in STREAMING_OPERATION_IDS:
            raise ValueError(f"{operation_id} is not a streaming operation")
        _validate_body(operation, json)
        async with self._client.stream(
            operation.method,
            _operation_path(operation, operation_options.path_params),
            json=json,
            options=_request_options(
                operation,
                options=operation_options,
                default_accept="text/event-stream",
                base_url=self._client.base_url,
            ),
        ) as response:
            yield response
