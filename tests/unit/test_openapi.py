from __future__ import annotations

import inspect
import json
import re
from collections.abc import Callable
from typing import Any

import httpx
import pytest

from hubuum_client import (
    APIError,
    AsyncClient,
    AsyncResponseStream,
    AuthenticationInteractionError,
    Client,
    DecodeError,
    ObjectDataPatchOperation,
    OpenAPIOptions,
    RequestOptions,
    ResponseStream,
)
from hubuum_client._operations import (
    CAPABILITY_OPERATION_IDS,
    OPERATIONS,
    PUBLIC_OPERATION_IDS,
    STREAMING_OPERATION_IDS,
    SUPPORTED_OPERATIONS,
)
from hubuum_client.api import models

_PATH_PARAMETER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")


def _client(handler: Callable[[httpx.Request], httpx.Response]) -> Client:
    return Client("https://hubuum.test", token="token", transport=httpx.MockTransport(handler))


def _async_client(handler: Callable[[httpx.Request], httpx.Response]) -> AsyncClient:
    return AsyncClient(
        "https://hubuum.test",
        token="token",
        transport=httpx.MockTransport(handler),
    )


async def _resolve(value: Any) -> Any:
    return await value if inspect.isawaitable(value) else value


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("use_bearer", [False, True])
async def test_optional_interaction_bearer_is_explicit(
    asynchronous: bool, use_bearer: bool
) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.headers.get("authorization") == ("Bearer token" if use_bearer else None)
        return httpx.Response(200, json={})

    client = (_async_client if asynchronous else _client)(handler)
    try:
        await _resolve(
            client.openapi.call(
                "postApiV1AuthInteractions",
                json={},
                options=OpenAPIOptions(use_bearer=use_bearer),
            )
        )
    finally:
        await _resolve(client.close())


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_optional_bearer_requires_an_authenticated_client(asynchronous: bool) -> None:
    client = (AsyncClient if asynchronous else Client)(
        "https://hubuum.test", transport=httpx.MockTransport(lambda request: pytest.fail("I/O"))
    )
    try:
        with pytest.raises(AuthenticationInteractionError):
            await _resolve(
                client.openapi.call(
                    "postApiV1AuthInteractions",
                    json={},
                    options=OpenAPIOptions(use_bearer=True),
                )
            )
    finally:
        await _resolve(client.close())


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_bearer_override_is_restricted_to_optional_operations(asynchronous: bool) -> None:
    client = (_async_client if asynchronous else _client)(lambda request: pytest.fail("I/O"))
    try:
        with pytest.raises(ValueError, match="only supported"):
            await _resolve(
                client.openapi.call("getApiV1Config", options=OpenAPIOptions(use_bearer=True))
            )
    finally:
        await _resolve(client.close())


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_interaction_secret_is_not_replaced_by_bearer(asynchronous: bool) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.headers["authorization"] == "Hubuum-Interaction fixture-secret"
        return httpx.Response(200, json={})

    client = (_async_client if asynchronous else _client)(handler)
    try:
        await _resolve(
            client.openapi.call(
                "postApiV1AuthInteractionsByIdStatus",
                json={"client_id": "test"},
                options=OpenAPIOptions(
                    path_params={"id": "interaction"},
                    headers={"Authorization": "Hubuum-Interaction fixture-secret"},
                ),
            )
        )
    finally:
        await _resolve(client.close())


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("typed", [False, True])
async def test_browser_form_cookie_and_redirect_are_preserved(
    asynchronous: bool, typed: bool
) -> None:
    requests: list[httpx.Request] = []
    cookies = ("interaction=active; Secure", "entry=; Expires=Thu, 01 Jan 1970 00:00:00 GMT")

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        assert "authorization" not in request.headers
        if request.method == "GET":
            return httpx.Response(
                200, text="entry", headers={"Set-Cookie": "browser=fixture; Path=/; Secure"}
            )
        assert request.headers.get_list("Origin") == ["https://hubuum.test"]
        assert request.headers["cookie"] == "browser=fixture"
        assert dict(httpx.QueryParams(request.content)) == {"csrf": "a+b", "user_code": "a b"}
        return httpx.Response(
            303, headers=[("Location", "/next"), *(("Set-Cookie", c) for c in cookies)]
        )

    client = (_async_client if asynchronous else _client)(handler)
    try:
        await _resolve(client.openapi.call("getApiV1AuthInteractionsBrowser"))
        result = await _resolve(
            client.api.auth.post_auth_interactions_browser(
                body=models.CodeForm(csrf="a+b", user_code="a b")
            )
            if typed
            else client.openapi.call_response(
                "postApiV1AuthInteractionsBrowser", json={"csrf": "a+b", "user_code": "a b"}
            )
        )
        assert result.status_code == 303
        assert result.headers["location"] == "/next"
        assert result.set_cookies == cookies
        assert len(requests) == 2
    finally:
        await _resolve(client.close())


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_browser_form_secrets_are_redacted_from_errors(asynchronous: bool) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(401, text="csrf-secret password-secret")

    client = (_async_client if asynchronous else _client)(handler)
    try:

        async def invoke() -> None:
            await _resolve(
                client.openapi.call(
                    "postApiV1AuthInteractionsBrowserByIdCredentials",
                    json={"csrf": "csrf-secret", "name": "alice", "password": "password-secret"},
                    options=OpenAPIOptions(path_params={"id": "interaction"}),
                )
            )

        with pytest.raises(APIError) as error:
            await invoke()
        assert "csrf-secret" not in str(error.value)
        assert "password-secret" not in str(error.value)
    finally:
        await _resolve(client.close())


def test_manifest_deliberately_covers_all_target_operations() -> None:
    assert len(OPERATIONS) == 291
    assert len(SUPPORTED_OPERATIONS) == 291
    assert OPERATIONS["getApiV1SearchStream"].path == "/api/v1/search/stream"
    assert (
        OPERATIONS[
            "patchApiV1ClassesByNameByClassNameObjectsByNameByObjectNameData"
        ].request_media_type
        == "application/json-patch+json"
    )
    assert OPERATIONS["deleteApiV1ClassesByClassId"].response_media_types == ()
    assert OPERATIONS["getApiV1Config"].response_media_types == ("application/json",)
    assert OPERATIONS["patchApiV1IamMeSettings"].request_media_types == (
        "application/json",
        "application/json-patch+json",
        "application/merge-patch+json",
    )
    assert OPERATIONS["getApiV1ExportsByTaskIdOutput"].response_media_types == (
        "application/json",
        "text/csv",
        "text/html",
        "text/plain",
    )


@pytest.mark.parametrize("operation_id", tuple(OPERATIONS))
@pytest.mark.parametrize("asynchronous", [False, True])
async def test_every_manifest_operation_constructs_its_declared_request(
    operation_id: str, asynchronous: bool
) -> None:
    operation = OPERATIONS[operation_id]
    path_params = {name: f"value-{name}" for name in _PATH_PARAMETER.findall(operation.path)}
    expected_path = _PATH_PARAMETER.sub(
        lambda match: f"value-{match.group(1)}",
        operation.path,
    )
    body: dict[str, Any] | list[Any] | None = None
    if operation.request_media_type == "application/json-patch+json":
        body = []
    elif operation.request_media_type is not None:
        body = {}

    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == operation.method, operation_id
        assert request.url.path == expected_path, operation_id
        if operation_id in PUBLIC_OPERATION_IDS | CAPABILITY_OPERATION_IDS:
            assert "authorization" not in request.headers, operation_id
        else:
            assert request.headers["authorization"] == "Bearer token", operation_id
        if operation.request_media_type is not None:
            assert request.headers["content-type"] == operation.request_media_type, operation_id
        return httpx.Response(204)

    options = OpenAPIOptions(path_params=path_params)
    if asynchronous:
        async with _async_client(handler) as async_client:
            if operation_id in STREAMING_OPERATION_IDS:
                async with async_client.openapi.stream(
                    operation_id, json=body, options=options
                ) as async_response:
                    assert async_response.status_code == 204
            else:
                assert (
                    await async_client.openapi.call(operation_id, json=body, options=options)
                    is None
                )
        return

    with _client(handler) as client:
        if operation_id in STREAMING_OPERATION_IDS:
            with client.openapi.stream(operation_id, json=body, options=options) as response:
                assert response.status_code == 204
        else:
            assert client.openapi.call(operation_id, json=body, options=options) is None


def test_openapi_call_formats_paths_media_types_and_response_modes() -> None:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        if request.url.path == "/api/v1/config":
            return httpx.Response(200, json={"pagination": {"max_page_limit": 250}})
        if request.url.path.endswith("/data"):
            return httpx.Response(200, json={"patched": True})
        if request.url.path.endswith("/output"):
            return httpx.Response(
                200, text="name,id\nhost,1\n", headers={"Content-Type": "text/csv"}
            )
        raise AssertionError(request.url)

    with _client(handler) as client:
        config = client.openapi.call("getApiV1Config")
        patched = client.openapi.call(
            "patchApiV1ClassesByNameByClassNameObjectsByNameByObjectNameData",
            json=[{"op": "add", "path": "/facts", "value": {"serial": "A"}}],
            options=OpenAPIOptions(
                path_params={"class_name": "Hosts 2", "object_name": "123/name"},
                headers={
                    "Idempotency-Key": "patch-1",
                    "content-type": "text/plain",
                    "accept": "text/plain",
                },
            ),
        )
        exported = client.openapi.call(
            "getApiV1ExportsByTaskIdOutput",
            options=OpenAPIOptions(path_params={"task_id": 7}, accept="text/csv"),
        )

    assert config == {"pagination": {"max_page_limit": 250}}
    assert patched == {"patched": True}
    assert exported == "name,id\nhost,1\n"
    assert "authorization" not in requests[0].headers
    assert requests[1].url.raw_path == (
        b"/api/v1/classes/by-name/Hosts%202/objects/by-name/123%2Fname/data"
    )
    assert requests[1].headers["authorization"] == "Bearer token"
    assert requests[1].headers["content-type"] == "application/json-patch+json"
    assert requests[1].headers["accept"] == "application/json"
    assert requests[1].headers["idempotency-key"] == "patch-1"
    assert json.loads(requests[1].content) == [
        {"op": "add", "path": "/facts", "value": {"serial": "A"}}
    ]
    assert requests[2].headers["accept"] == "text/csv"


def test_openapi_call_selects_one_declared_request_media_type() -> None:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(200, json={"revision": 2, "settings": {"theme": "dark"}})

    with _client(handler) as client:
        result = client.openapi.call(
            "patchApiV1IamMeSettings",
            json=[{"op": "replace", "path": "/theme", "value": "dark"}],
            options=OpenAPIOptions(content_type="application/json-patch+json"),
        )
        with pytest.raises(ValueError, match="unsupported content type"):
            client.openapi.call(
                "patchApiV1IamMeSettings",
                json={},
                options=OpenAPIOptions(content_type="text/plain"),
            )

    assert result == {"revision": 2, "settings": {"theme": "dark"}}
    assert requests[0].headers["content-type"] == "application/json-patch+json"


@pytest.mark.parametrize(
    ("call", "message"),
    [
        (
            lambda client: client.openapi.call("missingOperation"),
            "unknown",
        ),
        (
            lambda client: client.openapi.call(
                "getApiV1TasksByTaskId",
                options=OpenAPIOptions(),
            ),
            "missing",
        ),
        (
            lambda client: client.openapi.call(
                "getApiV1Config",
                options=OpenAPIOptions(path_params={"extra": 1}),
            ),
            "unexpected",
        ),
        (
            lambda client: client.openapi.call("getApiV1Config", json={}),
            "does not define",
        ),
        (
            lambda client: client.openapi.call("postApiV1Imports"),
            "requires",
        ),
        (
            lambda client: client.openapi.call(
                "getApiV1SearchStream",
                options=OpenAPIOptions(params={"q": "server"}),
            ),
            "streaming",
        ),
    ],
)
def test_openapi_call_rejects_contract_mismatches(
    call: Callable[[Client], object],
    message: str,
) -> None:
    with (
        _client(lambda request: pytest.fail(f"unexpected request: {request.url}")) as client,
        pytest.raises(ValueError, match=message),
    ):
        call(client)


def test_openapi_stream_is_incremental_and_restricted_to_stream_operations() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.headers["accept"] == "text/event-stream"
        assert request.url.params["q"] == "server"
        return httpx.Response(
            200,
            text='event: result\ndata: {"kind":"object"}\n\n',
            headers={"Content-Type": "text/event-stream"},
        )

    with _client(handler) as client:
        with client.openapi.stream(
            "getApiV1SearchStream",
            options=OpenAPIOptions(params={"q": "server"}),
        ) as response:
            assert response.status_code == 200
            assert list(response.iter_lines()) == [
                "event: result",
                'data: {"kind":"object"}',
                "",
            ]
        with (
            pytest.raises(ValueError, match="not a streaming"),
            client.openapi.stream("getApiV1Config"),
        ):
            pass


async def test_async_openapi_call_and_stream_match_sync_behavior() -> None:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        if request.url.path == "/api/v1/search/stream":
            return httpx.Response(200, text="data: done\n\n")
        return httpx.Response(200, json={"id": 9})

    async with _async_client(handler) as client:
        assert len(client.openapi.operation_ids) == 291
        assert client.openapi.operation("getApiV1TasksByTaskId").method == "GET"
        result = await client.openapi.call(
            "getApiV1TasksByTaskId",
            options=OpenAPIOptions(path_params={"task_id": 9}),
        )
        async with client.openapi.stream(
            "getApiV1SearchStream",
            options=OpenAPIOptions(params={"q": "done"}),
        ) as response:
            lines = [line async for line in response.iter_lines()]
        with pytest.raises(ValueError, match="streaming"):
            await client.openapi.call("getApiV1SearchStream")
        with pytest.raises(ValueError, match="not a streaming"):
            async with client.openapi.stream("getApiV1Config"):
                pass

    assert result == {"id": 9}
    assert lines == ["data: done", ""]
    assert requests[0].url.path == "/api/v1/tasks/9"


def test_openapi_invalid_json_does_not_fall_back_to_text() -> None:
    with (
        _client(
            lambda request: httpx.Response(
                200,
                text="not-json",
                headers={"Content-Type": "application/json"},
            )
        ) as client,
        pytest.raises(DecodeError),
    ):
        client.openapi.call("getApiV1Config")


def test_openapi_binary_empty_and_operation_metadata() -> None:
    responses = iter(
        (
            httpx.Response(
                200,
                content=b"\x00\x01",
                headers={"Content-Type": "application/octet-stream"},
            ),
            httpx.Response(205),
        )
    )

    with _client(lambda request: next(responses)) as client:
        assert len(client.openapi.operation_ids) == 291
        assert client.openapi.operation("getApiV1Config").path == "/api/v1/config"
        assert client.openapi.call("getApiV1Config") == b"\x00\x01"
        assert client.openapi.call("getApiV1Config") is None


def test_stream_wrappers_delegate_all_response_modes() -> None:
    sync = ResponseStream(
        httpx.Response(
            200,
            content=b"first\nsecond\n",
            headers={"X-Stream": "sync"},
        )
    )

    assert sync.status_code == 200
    assert sync.headers["x-stream"] == "sync"
    assert b"".join(sync.iter_bytes()) == b"first\nsecond\n"
    assert "".join(sync.iter_text()) == "first\nsecond\n"
    assert list(sync.iter_lines()) == ["first", "second"]


async def test_async_stream_wrapper_delegates_all_response_modes() -> None:
    stream = AsyncResponseStream(
        httpx.Response(
            200,
            content=b"first\nsecond\n",
            headers={"X-Stream": "async"},
        )
    )

    assert stream.status_code == 200
    assert stream.headers["x-stream"] == "async"
    assert b"".join([chunk async for chunk in stream.iter_bytes()]) == b"first\nsecond\n"
    assert "".join([chunk async for chunk in stream.iter_text()]) == "first\nsecond\n"
    assert [line async for line in stream.iter_lines()] == ["first", "second"]


def test_failed_stream_response_is_read_mapped_and_closed() -> None:
    captured: list[httpx.Response] = []

    def handler(request: httpx.Request) -> httpx.Response:
        response = httpx.Response(503, json={"error": "Unavailable", "message": "try later"})
        captured.append(response)
        return response

    with (
        _client(handler) as client,
        pytest.raises(APIError, match="try later"),
        client.stream("GET", "/api/v1/search/stream"),
    ):
        pass

    assert captured[0].is_closed


async def test_async_failed_stream_response_is_read_mapped_and_closed() -> None:
    captured: list[httpx.Response] = []

    def handler(request: httpx.Request) -> httpx.Response:
        response = httpx.Response(503, json={"error": "Unavailable", "message": "try later"})
        captured.append(response)
        return response

    async with _async_client(handler) as client:
        with pytest.raises(APIError, match="try later"):
            async with client.stream("GET", "/api/v1/search/stream"):
                pass

    assert captured[0].is_closed


def test_object_data_patch_operation_enforces_rfc_member_shapes_without_losing_null() -> None:
    add_null = ObjectDataPatchOperation(op="add", path="/optional", value=None)
    move = ObjectDataPatchOperation(op="move", path="/new", from_path="/old")

    assert add_null.payload() == {"op": "add", "path": "/optional", "value": None}
    assert move.payload() == {"op": "move", "path": "/new", "from": "/old"}
    with pytest.raises(ValueError, match="require value"):
        ObjectDataPatchOperation(op="add", path="/missing")
    with pytest.raises(ValueError, match="require from"):
        ObjectDataPatchOperation(op="move", path="/new")
    with pytest.raises(ValueError, match="only valid"):
        ObjectDataPatchOperation(op="remove", path="/old", value="secret")
    with pytest.raises(ValueError, match="only valid"):
        ObjectDataPatchOperation(op="remove", path="/old", from_path="/other")
    with pytest.raises(ValueError, match="valid dictionary"):
        ObjectDataPatchOperation.model_validate("not-an-operation")


_SEARCH_BODY = {
    "version": 1,
    "target": {"kind": "object", "class": {"name": "Servers"}},
    "filter": {
        "op": "field",
        "predicate": {"field": "name", "operator": "equals", "value": "web-01"},
    },
}


def _structured_search_handler(request: httpx.Request) -> httpx.Response:
    assert request.method == "POST"
    assert request.headers["authorization"] == "Bearer token"
    assert request.headers["content-type"] == "application/json"
    assert json.loads(request.content) == _SEARCH_BODY
    if request.url.path == "/api/v1/search/stream":
        assert request.headers["accept"] == "text/event-stream"
        return httpx.Response(
            200,
            text='event: done\ndata: {"version":1,"kind":"object","next":null}\n\n',
            headers={"Content-Type": "text/event-stream"},
        )
    assert request.url.path == "/api/v1/search"
    return httpx.Response(200, json={"version": 1, "kind": "object", "results": []})


def test_structured_search_json_and_post_stream() -> None:
    with _client(_structured_search_handler) as client:
        assert client.openapi.call("postApiV1Search", json=_SEARCH_BODY) == {
            "version": 1,
            "kind": "object",
            "results": [],
        }
        with client.openapi.stream("postApiV1SearchStream", json=_SEARCH_BODY) as response:
            assert list(response.iter_lines()) == [
                "event: done",
                'data: {"version":1,"kind":"object","next":null}',
                "",
            ]


async def test_async_structured_search_json_and_post_stream() -> None:
    async with _async_client(_structured_search_handler) as client:
        assert await client.openapi.call("postApiV1Search", json=_SEARCH_BODY) == {
            "version": 1,
            "kind": "object",
            "results": [],
        }
        async with client.openapi.stream("postApiV1SearchStream", json=_SEARCH_BODY) as response:
            assert [line async for line in response.iter_lines()] == [
                "event: done",
                'data: {"version":1,"kind":"object","next":null}',
                "",
            ]


@pytest.mark.parametrize(
    ("operation_id", "body", "message"),
    [
        ("postApiV1SearchStream", None, "requires a request body"),
        ("getApiV1SearchStream", {}, "does not define a request body"),
    ],
)
def test_stream_validates_body_before_io(
    operation_id: str, body: dict[str, Any] | None, message: str
) -> None:
    with (
        _client(lambda request: pytest.fail("unexpected request")) as client,
        pytest.raises(ValueError, match=message),
        client.openapi.stream(operation_id, json=body),
    ):
        pass


@pytest.mark.parametrize(
    ("operation_id", "body", "message"),
    [
        ("postApiV1SearchStream", None, "requires a request body"),
        ("getApiV1SearchStream", {}, "does not define a request body"),
    ],
)
async def test_async_stream_validates_body_before_io(
    operation_id: str, body: dict[str, Any] | None, message: str
) -> None:
    async with _async_client(lambda request: pytest.fail("unexpected request")) as client:
        with pytest.raises(ValueError, match=message):
            async with client.openapi.stream(operation_id, json=body):
                pass


_RESTORE_CONFIRM_BODY = {
    "restore_capability": "private-restore-capability",
    "sha256": "a" * 64,
    "confirmation": "REPLACE ALL HUBUUM DATA",
}


def _restore_handler(request: httpx.Request) -> httpx.Response:
    if request.url.path.endswith("/confirm"):
        assert json.loads(request.content) == _RESTORE_CONFIRM_BODY
        assert request.headers["authorization"] == "Bearer token"
        return httpx.Response(202, json={"id": 7, "status": "confirmed"})
    capability = request.headers["x-hubuum-restore-capability"]
    assert request.url.path == "/api/v1/restores/7/status"
    assert "authorization" not in request.headers
    return httpx.Response(
        403,
        json={"error": "Forbidden", "message": f"Rejected {capability}"},
        headers={"X-Request-ID": capability},
    )


def _restore_options() -> OpenAPIOptions:
    return OpenAPIOptions(
        path_params={"restore_id": 7},
        headers={"X-Hubuum-Restore-Capability": "private-restore-capability"},
    )


def test_restore_acceptance_and_capability_only_status_redaction() -> None:
    options = _restore_options()
    with _client(_restore_handler) as client:
        assert client.openapi.call(
            "postApiV1RestoresByRestoreIdConfirm", json=_RESTORE_CONFIRM_BODY, options=options
        ) == {"id": 7, "status": "confirmed"}
    with (
        Client("https://hubuum.test", transport=httpx.MockTransport(_restore_handler)) as client,
        pytest.raises(APIError) as captured,
    ):
        client.openapi.call("getApiV1RestoresByRestoreIdStatus", options=options)
    assert "private-restore-capability" not in str(captured.value)
    assert "private-restore-capability" not in repr(captured.value)
    assert captured.value.message == "Rejected <redacted>"
    assert captured.value.request_id == "<redacted>"
    assert "private-restore-capability" not in repr(options)


async def test_async_restore_acceptance_and_capability_only_status_redaction() -> None:
    options = _restore_options()
    async with _async_client(_restore_handler) as client:
        assert await client.openapi.call(
            "postApiV1RestoresByRestoreIdConfirm", json=_RESTORE_CONFIRM_BODY, options=options
        ) == {"id": 7, "status": "confirmed"}
    async with AsyncClient(
        "https://hubuum.test", transport=httpx.MockTransport(_restore_handler)
    ) as client:
        with pytest.raises(APIError) as captured:
            await client.openapi.call("getApiV1RestoresByRestoreIdStatus", options=options)
    assert "private-restore-capability" not in str(captured.value)
    assert "private-restore-capability" not in repr(captured.value)
    assert captured.value.message == "Rejected <redacted>"
    assert captured.value.request_id == "<redacted>"


@pytest.mark.parametrize("options_type", [RequestOptions, OpenAPIOptions])
def test_request_option_representations_omit_credentials(
    options_type: type[RequestOptions] | type[OpenAPIOptions],
) -> None:
    options = options_type(
        headers={"X-Hubuum-Restore-Capability": "private-capability"},
        params={"token": "private-query-token"},
    )
    assert "private-capability" not in repr(options)
    assert "private-query-token" not in repr(options)
    assert options.headers == {"X-Hubuum-Restore-Capability": "private-capability"}
    assert options.params == {"token": "private-query-token"}
