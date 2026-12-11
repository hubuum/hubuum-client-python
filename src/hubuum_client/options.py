"""Typed client and request configuration objects."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import TypeAlias

import httpx

ParamValue: TypeAlias = str | int | float | bool | None
Params: TypeAlias = (
    Mapping[str, ParamValue | Sequence[ParamValue]]
    | list[tuple[str, ParamValue]]
    | tuple[tuple[str, ParamValue], ...]
    | str
    | bytes
    | None
)


@dataclass(frozen=True, slots=True)
class ClientOptions:
    """Connection behavior shared by synchronous and asynchronous clients."""

    timeout: float | httpx.Timeout = 30.0
    verify: bool | str = True
    user_agent: str | None = None
    authentication_browser_origin: str | None = field(default=None, repr=False)


@dataclass(frozen=True, slots=True)
class RequestOptions:
    """Transport controls for one origin-locked request."""

    params: Params = field(default=None, repr=False)
    headers: Mapping[str, str] | None = field(default=None, repr=False)
    authenticated: bool = True


@dataclass(frozen=True, slots=True)
class OpenAPIOptions:
    """Path, query, header, and response controls for an OpenAPI operation."""

    path_params: Mapping[str, str | int] | None = None
    params: Params = field(default=None, repr=False)
    headers: Mapping[str, str] | None = field(default=None, repr=False)
    accept: str | None = None
    content_type: str | None = None
    use_bearer: bool = False
