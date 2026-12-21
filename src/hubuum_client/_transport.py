"""Shared HTTP safety, decoding, and error helpers."""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from contextlib import suppress
from datetime import UTC, datetime, timedelta
from enum import StrEnum
from ipaddress import ip_address
from types import MappingProxyType
from typing import Any, Generic, TypeVar, cast
from urllib.parse import quote_plus, unquote, urlsplit
from uuid import UUID

import httpx
from pydantic import BaseModel, TypeAdapter, ValidationError

from ._operations import OPERATIONS
from .errors import (
    APIError,
    AuthenticationError,
    ConfigurationError,
    ConflictError,
    DecodeError,
    NotFoundError,
    PermissionDeniedError,
    PreconditionFailedError,
    RateLimitError,
    ReauthenticationRequiredError,
    TransportError,
)
from .models import APIModel, APIResponse, ServerEvent, _api_json_default
from .options import OpenAPIOptions, Params

T = TypeVar("T", bound=BaseModel)
ContentTypeT = TypeVar("ContentTypeT", bound=StrEnum)
APIValueT = TypeVar("APIValueT")
_REDACTED = "<redacted>"
_SENSITIVE_KEY_PARTS = (
    "api_key",
    "apikey",
    "authorization",
    "capability",
    "approval",
    "cookie",
    "credential",
    "password",
    "passwd",
    "secret",
    "nonce",
    "receipt",
    "token",
)
_SENSITIVE_BODY_KEYS = {
    "auth_config",
    "body_override",
    "body_template",
    "config",
    "definition",
    "headers_template",
    "history",
    "operation",
    "parameters",
    "settings",
    "sha256",
    "state",
    "template",
    "url_template",
}
_MAX_PATH_DECODING_PASSES = 8
_MAX_IDEMPOTENCY_KEY_BYTES = 255
_ASCII_CONTROL_END = 32
_ASCII_DELETE = 127
_MAX_PORT = 65_535
_LEAP_SECOND = 60
_MONTHS = {
    "Jan": 1,
    "Feb": 2,
    "Mar": 3,
    "Apr": 4,
    "May": 5,
    "Jun": 6,
    "Jul": 7,
    "Aug": 8,
    "Sep": 9,
    "Oct": 10,
    "Nov": 11,
    "Dec": 12,
}
_SHORT_WEEKDAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
_LONG_WEEKDAYS = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
)
_SHORT_WEEKDAY_PATTERN = r"(?P<weekday>Mon|Tue|Wed|Thu|Fri|Sat|Sun)"
_LONG_WEEKDAY_PATTERN = r"(?P<weekday>Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)"
_MONTH_PATTERN = r"(?P<month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
_TIME_PATTERN = r"(?P<hour>[0-9]{2}):(?P<minute>[0-9]{2}):(?P<second>[0-9]{2})"
_IMF_FIXDATE = re.compile(
    rf"{_SHORT_WEEKDAY_PATTERN}, (?P<day>[0-9]{{2}}) {_MONTH_PATTERN} "
    rf"(?P<year>[0-9]{{4}}) {_TIME_PATTERN} GMT"
)
_RFC850_DATE = re.compile(
    rf"{_LONG_WEEKDAY_PATTERN}, (?P<day>[0-9]{{2}})-{_MONTH_PATTERN}-"
    rf"(?P<year>[0-9]{{2}}) {_TIME_PATTERN} GMT"
)
_ASCTIME_DATE = re.compile(
    rf"{_SHORT_WEEKDAY_PATTERN} {_MONTH_PATTERN} (?P<day>[0-9]{{2}}| [0-9]) "
    rf"{_TIME_PATTERN} (?P<year>[0-9]{{4}})"
)


def _reject_ambiguous_characters(value: str, *, label: str) -> None:
    if "\\" in value or any(
        ord(character) < _ASCII_CONTROL_END or ord(character) == _ASCII_DELETE
        for character in value
    ):
        raise ConfigurationError(f"{label} must not contain backslashes or control characters")


def _validate_url_path(path: str, *, label: str) -> None:
    """Reject traversal and ambiguous path syntax through repeated decoding."""
    decoded = path
    for _ in range(_MAX_PATH_DECODING_PASSES):
        _reject_ambiguous_characters(decoded, label=label)
        if any(segment in {".", ".."} for segment in decoded.split("/")):
            raise ConfigurationError(f"{label} must not contain traversal segments")
        next_decoded = unquote(decoded)
        if next_decoded == decoded:
            return
        decoded = next_decoded
    raise ConfigurationError(f"{label} contains excessive nested URL encoding")


def normalize_base_url(value: str) -> str:
    """Validate and normalize the caller-supplied server base URL."""
    _reject_ambiguous_characters(value, label="base_url")
    parsed = urlsplit(value)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ConfigurationError("base_url must be an absolute http or https URL")
    try:
        port = parsed.port
    except ValueError as error:
        raise ConfigurationError("base_url contains an invalid port") from error
    if parsed.hostname is None or (port is not None and not 1 <= port <= _MAX_PORT):
        raise ConfigurationError("base_url must contain a valid host and port")
    if parsed.username is not None or parsed.password is not None:
        raise ConfigurationError("base_url must not contain credentials")
    if parsed.query or parsed.fragment:
        raise ConfigurationError("base_url must not contain a query string or fragment")
    _validate_url_path(parsed.path, label="base_url path")
    return value.rstrip("/") + "/"


def authentication_browser_origin(value: str | None, base_url: str) -> str:
    if value is None:
        return base_url
    normalized = normalize_base_url(value)
    parsed = urlsplit(value)
    if (
        parsed.path not in {"", "/"}
        or "?" in value
        or "#" in value
        or any(c.isspace() for c in value)
    ):
        raise ConfigurationError("Expected a browser origin without a path, query or fragment")
    if parsed.scheme == "http" and parsed.hostname != "localhost":
        try:
            loopback = ip_address(parsed.hostname or "").is_loopback
        except ValueError:
            loopback = False
        if not loopback:
            raise ConfigurationError("HTTP browser origins require a loopback address")
    return normalized


def validate_relative_path(path: str) -> str:
    """Reject origins and traversal before a relative API route reaches httpx."""
    _reject_ambiguous_characters(path, label="API path")
    parsed = urlsplit(path)
    if not path.startswith("/") or path.startswith("//") or parsed.scheme or parsed.netloc:
        raise ConfigurationError("API path must be an absolute-path reference on the server")
    _validate_url_path(parsed.path, label="API path")
    if parsed.query or parsed.fragment:
        raise ConfigurationError(
            "pass query parameters through RequestOptions(params=...), not in the API path"
        )
    return path.removeprefix("/")


def prepare_request_headers(
    headers: Mapping[str, str] | None, bearer_token: str | None
) -> httpx.Headers:
    """Build case-insensitive headers without allowing origin authority changes."""
    for name, value in (headers or {}).items():
        if (
            name.casefold() == "idempotency-key"
            and not 1 <= len(value.encode()) <= _MAX_IDEMPOTENCY_KEY_BYTES
        ):
            raise ConfigurationError("Idempotency-Key must contain between 1 and 255 bytes")
    prepared = httpx.Headers(headers)
    if "host" in prepared:
        raise ConfigurationError(
            "the Host header is derived from base_url and cannot be overridden"
        )
    if bearer_token is not None:
        prepared["Authorization"] = f"Bearer {bearer_token}"
    return prepared


def json_body(value: BaseModel | Mapping[str, Any] | list[Any] | None) -> Any:
    if isinstance(value, APIModel):
        return value.wire_payload()
    if isinstance(value, BaseModel):
        payload_method = getattr(value, "payload", None)
        if callable(payload_method):
            return payload_method()
        return value.model_dump(mode="json", exclude_none=True, exclude_unset=True)
    return value


def form_body(value: Any) -> dict[str, str]:
    """Validate form fields without exposing rejected values."""
    if not isinstance(value, Mapping) or not all(
        isinstance(key, str) and isinstance(item, str) for key, item in value.items()
    ):
        raise ValueError("Form bodies must contain only string fields")
    return dict(value)


def _sensitive_key(value: object) -> bool:
    if not isinstance(value, str):
        return False
    normalized = value.casefold().replace("-", "_")
    return normalized in {"code", "csrf", "state", "user_code"} or any(
        part in normalized for part in _SENSITIVE_KEY_PARTS
    )


def _collect_sensitive_values(value: Any, result: set[str], *, sensitive: bool = False) -> None:
    if isinstance(value, Mapping):
        for key, item in value.items():
            _collect_sensitive_values(
                item,
                result,
                sensitive=sensitive or _sensitive_key(key) or key in _SENSITIVE_BODY_KEYS,
            )
    elif isinstance(value, (list, tuple)):
        for item in value:
            _collect_sensitive_values(item, result, sensitive=sensitive)
    elif sensitive and isinstance(value, str) and value:
        result.add(value)
        # URL validation failures may echo only the embedded credential rather
        # than the complete configured URL. Never retain either form.
        if "://" in value:
            with suppress(ValueError):
                url = urlsplit(value)
                if url.password:
                    result.update((url.password, unquote(url.password)))
                for key, item in httpx.QueryParams(url.query).multi_items():
                    if _sensitive_key(key) and item:
                        result.add(item)


def sensitive_request_values(
    headers: httpx.Headers,
    body: Any,
    params: Params = None,
) -> set[str]:
    """Return exact secret strings that must never survive into an exception."""
    result: set[str] = set()
    for name, value in headers.multi_items():
        if _sensitive_key(name) and value:
            result.add(value)
            scheme, separator, credential = value.partition(" ")
            if (
                separator
                and scheme.casefold() in {"basic", "bearer", "hubuum-interaction"}
                and credential
            ):
                result.add(credential)
    for name, value in httpx.QueryParams(params).multi_items():
        if _sensitive_key(name) and value:
            result.add(value)
            result.add(quote_plus(value, safe=""))
    _collect_sensitive_values(body, result)
    return result


def redact_text(value: str, secrets: set[str]) -> str:
    """Redact known request secrets from diagnostic text."""
    for secret in sorted(secrets, key=len, reverse=True):
        value = value.replace(secret, _REDACTED)
    return value


def _redact_sensitive_data(value: Any, secrets: set[str]) -> Any:
    if isinstance(value, Mapping):
        return {
            key: _REDACTED if _sensitive_key(key) else _redact_sensitive_data(item, secrets)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [_redact_sensitive_data(item, secrets) for item in value]
    if isinstance(value, tuple):
        return tuple(_redact_sensitive_data(item, secrets) for item in value)
    if isinstance(value, str):
        return redact_text(value, secrets)
    return value


def _response_request_secrets(response: httpx.Response) -> set[str]:
    request = response.request
    body: Any = None
    with suppress(UnicodeDecodeError, ValueError):
        if request.headers.get("content-type", "").split(";", 1)[0] == (
            "application/x-www-form-urlencoded"
        ):
            body = dict(httpx.QueryParams(request.content))
        else:
            body = json.loads(request.content) if request.content else None
    return sensitive_request_values(request.headers, body, request.url.params)


def validation_error_reason(error: TypeError | ValueError, response: httpx.Response) -> str:
    """Format decoding failures without retaining rejected input values."""
    if isinstance(error, ValidationError):
        reason = json.dumps(error.errors(include_input=False, include_url=False), default=str)
    else:
        reason = str(error)
    return redact_text(reason, _response_request_secrets(response))


def safe_response_url(response: httpx.Response) -> str:
    return str(response.request.url.copy_with(query=None, fragment=None))


def stream_read_error(response: httpx.Response) -> TransportError:
    """Do not expose HTTPX exceptions containing the original request."""
    return TransportError(
        response.request.method, safe_response_url(response), "Response stream interrupted"
    )


def _parse_http_date(value: str, *, received_at: datetime) -> datetime | None:
    received_at = (
        received_at.replace(tzinfo=UTC)
        if received_at.tzinfo is None
        else received_at.astimezone(UTC)
    )
    match = _IMF_FIXDATE.fullmatch(value)
    weekdays = _SHORT_WEEKDAYS
    rfc850 = False
    if match is None:
        match = _RFC850_DATE.fullmatch(value)
        weekdays = _LONG_WEEKDAYS
        rfc850 = match is not None
    if match is None:
        match = _ASCTIME_DATE.fullmatch(value)
        weekdays = _SHORT_WEEKDAYS
    if match is None:
        return None

    try:
        month = _MONTHS[match.group("month")]
        day = int(match.group("day").strip())
        hour = int(match.group("hour"))
        minute = int(match.group("minute"))
        second = int(match.group("second"))
        if second > _LEAP_SECOND:
            return None
        year = int(match.group("year"))
        if rfc850:
            year += received_at.year // 100 * 100
            if year > received_at.year + 50 or (
                year == received_at.year + 50
                and (month, day, hour, minute, second)
                > (
                    received_at.month,
                    received_at.day,
                    received_at.hour,
                    received_at.minute,
                    received_at.second,
                )
            ):
                year -= 100
        parsed = datetime(year, month, day, hour, minute, min(second, 59), tzinfo=UTC)
        if match.group("weekday") != weekdays[parsed.weekday()]:
            return None
        return parsed + timedelta(seconds=second == _LEAP_SECOND)
    except (KeyError, ValueError, OverflowError):
        return None


def _parse_retry_after(value: str | None, *, received_at: datetime) -> float | None:
    if value is None:
        return None
    value = value.strip(" \t")
    if value.isascii() and value.isdigit():
        try:
            return float(int(value))
        except (ValueError, OverflowError):
            return None
    retry_at = _parse_http_date(value, received_at=received_at)
    if retry_at is None:
        return None
    if received_at.tzinfo is None:
        received_at = received_at.replace(tzinfo=UTC)
    try:
        return max(0.0, (retry_at - received_at.astimezone(UTC)).total_seconds())
    except (ValueError, OverflowError):
        return None


def raise_api_error(response: httpx.Response) -> None:
    """Map a failed HTTP response onto the public exception hierarchy."""
    if response.is_success:
        return

    body: Any
    error: str | None = None
    message: str | None = None
    reason: str | None = None
    reauthentication_required = False
    secrets = _response_request_secrets(response)
    try:
        body = response.json()
        reauthentication_required = (
            isinstance(body, dict) and body.get("reason") == "reauthentication_required"
        )
        body = _redact_sensitive_data(body, secrets)
        if isinstance(body, dict):
            raw_error = body.get("error")
            raw_message = body.get("message")
            error = raw_error if isinstance(raw_error, str) else None
            message = raw_message if isinstance(raw_message, str) else None
            raw_reason = body.get("reason")
            reason = raw_reason if isinstance(raw_reason, str) else None
    except ValueError:
        body = redact_text(response.text, secrets)

    error_type: type[APIError]
    error_type = {
        401: AuthenticationError,
        403: PermissionDeniedError,
        404: NotFoundError,
        409: ConflictError,
        412: PreconditionFailedError,
        429: RateLimitError,
    }.get(response.status_code, APIError)
    if response.status_code == httpx.codes.FORBIDDEN and reauthentication_required:
        error_type = ReauthenticationRequiredError
    api_error = error_type(
        method=response.request.method,
        url=safe_response_url(response),
        status_code=response.status_code,
        error=error,
        message=message,
        response_body=body,
        request_id=redact_text(response.headers.get("x-request-id", ""), secrets) or None,
        reason=reason,
        correlation_id=redact_text(response.headers.get("x-correlation-id", ""), secrets) or None,
        retryable=body["retryable"]
        if isinstance(body, dict) and isinstance(body.get("retryable"), bool)
        else None,
        retry_after=_parse_retry_after(
            response.headers.get("retry-after"),
            received_at=datetime.now(UTC),
        ),
    )
    raise api_error


def decode_model(response: httpx.Response, model: type[T]) -> T:
    try:
        return model.model_validate(response.json())
    except (ValueError, ValidationError) as error:
        decode_error = DecodeError(
            method=response.request.method,
            url=safe_response_url(response),
            status_code=response.status_code,
            reason=validation_error_reason(error, response),
        )
    # Validation errors retain raw input, including newly issued secrets.
    raise decode_error


def decode_model_list(response: httpx.Response, model: type[T]) -> list[T]:
    """Decode a typed array without retaining invalid response inputs in errors."""
    try:
        value = response.json()
        if not isinstance(value, list):
            raise TypeError("expected a JSON array")
        return [model.model_validate(item) for item in value]
    except (TypeError, ValueError, ValidationError) as error:
        decode_error = DecodeError(
            method=response.request.method,
            url=safe_response_url(response),
            status_code=response.status_code,
            reason=validation_error_reason(error, response),
        )
    raise decode_error


def decode_content_type(
    response: httpx.Response,
    content_types: type[ContentTypeT],
    *,
    default: ContentTypeT,
) -> ContentTypeT:
    """Decode a successful response's base media type into a string enum."""
    value = response.headers.get("content-type", default.value).partition(";")[0]
    try:
        return content_types(value.strip().lower())
    except ValueError as error:
        raise DecodeError(
            response.request.method,
            safe_response_url(response),
            response.status_code,
            f"unsupported response Content-Type: {value!r}",
        ) from error


def decode_json(response: httpx.Response) -> Any:
    if response.status_code in {204, 205} or not response.content:
        return None
    try:
        return response.json()
    except ValueError as error:
        raise DecodeError(
            method=response.request.method,
            url=safe_response_url(response),
            status_code=response.status_code,
            reason=str(error),
        ) from error


def decode_json_object(response: httpx.Response) -> dict[str, object]:
    """Decode an object response without retaining malformed response data."""
    value = decode_json(response)
    if not isinstance(value, dict):
        raise DecodeError(
            response.request.method,
            safe_response_url(response),
            response.status_code,
            "expected a JSON object",
        )
    return value


def decode_json_object_list(response: httpx.Response) -> list[dict[str, object]]:
    """Decode an array of objects with the shared malformed-response contract."""
    value = decode_json(response)
    if not isinstance(value, list) or not all(isinstance(item, dict) for item in value):
        raise DecodeError(
            response.request.method,
            safe_response_url(response),
            response.status_code,
            "expected a JSON array of objects",
        )
    return value


def decode_html(response: httpx.Response) -> str:
    """Read a retained HTML report without accepting an unexpected response format."""
    content_type = response.headers.get("content-type", "").partition(";")[0].strip().lower()
    if content_type != "text/html":
        raise DecodeError(
            response.request.method,
            safe_response_url(response),
            response.status_code,
            "expected a text/html response",
        )
    return response.text


def api_body(
    value: object,
    adapters: Mapping[str, TypeAdapter[APIValueT]],
    *,
    content_type: str | None,
    optional: bool,
) -> Any:
    """Validate a typed payload and intentionally reveal its wire secrets."""
    if value is None and optional:
        return None
    try:
        adapter = adapters[content_type or ""]
        validated = adapter.validate_python(value)
        data = adapter.dump_python(validated, by_alias=True, exclude_unset=True)
        return json.loads(json.dumps(data, default=_api_json_default))
    except (KeyError, TypeError, ValueError):
        error = ValueError("Invalid typed API request body")
    raise error


def bounded_timeout(timeout: httpx.Timeout, seconds: float) -> dict[str, float]:
    """Cap each HTTP phase without extending shorter configured timeouts."""
    return {
        key: min(seconds, value) if value is not None else seconds
        for key, value in timeout.as_dict().items()
    }


def uuid_path(value: UUID | str) -> str:
    """Encode a UUID path segment, accepting valid strings from existing callers."""
    if isinstance(value, UUID):
        return str(value)
    if isinstance(value, str):
        with suppress(ValueError):
            return str(UUID(value))
    raise ValueError("Expected a UUID path parameter")


def api_options(  # noqa: PLR0913 -- path, query and header controls are independent wire locations.
    operation_id: str,
    path_params: Mapping[str, str | int],
    query: APIModel | None,
    header: APIModel | None,
    options: OpenAPIOptions | None,
    *,
    content_type: str | None,
    accept: str,
) -> OpenAPIOptions:
    """Combine typed controls with explicit extension parameters safely."""
    extra = options or OpenAPIOptions()
    if extra.path_params:
        raise ValueError("Use the typed method's path arguments instead of options.path_params")
    operation = OPERATIONS[operation_id]
    selected_accept = extra.accept or accept
    if operation.response_media_types and selected_accept not in operation.response_media_types:
        raise ValueError("Unsupported typed API response media type")
    params = httpx.QueryParams(extra.params)
    if query is not None:
        values = cast(dict[str, Any], query.wire_payload())
        params = params.merge({key: value for key, value in values.items() if value is not None})
    headers = httpx.Headers(extra.headers)
    if header is not None:
        values = cast(dict[str, Any], header.wire_payload())
        headers.update({key: str(value) for key, value in values.items() if value is not None})
    return OpenAPIOptions(
        path_params=path_params,
        params=list(params.multi_items()),
        headers=dict(headers),
        content_type=extra.content_type or content_type,
        accept=selected_accept,
        use_bearer=extra.use_bearer,
    )


def api_response(body: APIValueT, response: httpx.Response) -> APIResponse[APIValueT]:
    return APIResponse(
        body,
        response.status_code,
        MappingProxyType(dict(response.headers)),
        tuple(response.headers.get_list("set-cookie")),
    )


def decode_api_response(
    response: httpx.Response, adapters: Mapping[str, TypeAdapter[APIValueT]]
) -> APIResponse[APIValueT]:
    """Validate a contract response without retaining secret-bearing failures."""
    try:
        if response.status_code in {204, 205, 303} or (not response.content and "" in adapters):
            body = adapters[""].validate_python(None)
        else:
            media = response.headers.get("content-type", "").split(";", 1)[0].strip().casefold()
            adapter = adapters[media]
            body = (
                adapter.validate_json(response.content)
                if "json" in media
                else adapter.validate_python(response.text)
            )
    except (KeyError, TypeError, ValueError):
        error = DecodeError(
            response.request.method,
            safe_response_url(response),
            response.status_code,
            "Response does not match the typed API contract",
        )
    else:
        return api_response(body, response)
    raise error


class _ServerEventDecoder(Generic[APIValueT]):
    """Incremental SSE framing and model validation shared by both transports."""

    def __init__(
        self, response: httpx.Response, adapters: Mapping[str, TypeAdapter[APIValueT]]
    ) -> None:
        self._response = response
        self._adapters = adapters
        self._name = "message"
        self._data: list[str] = []

    def feed(self, line: str) -> ServerEvent[APIValueT] | None:
        if line:
            field, _, value = line.partition(":")
            value = value.removeprefix(" ")
            if field == "event":
                self._name = value
            elif field == "data":
                self._data.append(value)
            return None
        name, data = self._name, self._data
        self._name, self._data = "message", []
        if not data:
            return None
        try:
            body = self._adapters[name].validate_json("\n".join(data))
        except (KeyError, TypeError, ValueError):
            error = DecodeError(
                self._response.request.method,
                safe_response_url(self._response),
                self._response.status_code,
                "Invalid typed server-sent event",
            )
        else:
            return ServerEvent(name, body)
        raise error
