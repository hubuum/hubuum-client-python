"""Public exception hierarchy for the Hubuum client."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from http import HTTPStatus
from typing import Any
from uuid import UUID

from pydantic import ValidationError

from .models import ExpiredTaskReceipt


class HubuumError(Exception):
    """Base class for every library-defined exception."""


class WorkloadReason(StrEnum):
    API_CAPACITY_DEPLOYMENT = "api_capacity_deployment"
    API_CAPACITY_PRINCIPAL = "api_capacity_principal"
    API_CAPACITY_INPUT_BYTES = "api_capacity_input_bytes"
    API_CAPACITY_CANDIDATES = "api_capacity_candidates"
    API_CAPACITY_SOURCE_BYTES = "api_capacity_source_bytes"
    API_CAPACITY_OUTPUT_BYTES = "api_capacity_output_bytes"
    API_CAPACITY_DEADLINE_EXCEEDED = "api_capacity_deadline_exceeded"
    API_CAPACITY_IDENTITY_UNAVAILABLE = "api_capacity_identity_unavailable"
    API_CAPACITY_RECONCILIATION_REQUIRED = "api_capacity_reconciliation_required"
    TASK_CAPACITY_DEPLOYMENT = "task_capacity_deployment"
    TASK_CAPACITY_PRINCIPAL = "task_capacity_principal"
    TASK_CAPACITY_KIND = "task_capacity_kind"
    TASK_CAPACITY_PRINCIPAL_KIND = "task_capacity_principal_kind"
    TASK_CAPACITY_COLLECTION = "task_capacity_collection"
    TASK_CAPACITY_INTERNAL = "task_capacity_internal"
    TASK_CAPACITY_RESIDENT_BYTES = "task_capacity_resident_bytes"
    TASK_CAPACITY_CUMULATIVE_WORK = "task_capacity_cumulative_work"
    TASK_CAPACITY_IDENTITY_UNAVAILABLE = "task_capacity_identity_unavailable"
    TASK_CAPACITY_RECONCILIATION_REQUIRED = "task_capacity_reconciliation_required"
    IDEMPOTENCY_KEY_CONFLICT = "idempotency_key_conflict"
    IDEMPOTENCY_KEY_RESERVED = "idempotency_key_reserved"
    LEGACY_REQUEST_UNVERIFIABLE = "legacy_request_unverifiable"
    TASK_DETAILS_EXPIRED = "task_details_expired"


_WORKLOAD_REASONS: dict[int, set[WorkloadReason]] = {
    HTTPStatus.CONFLICT: {
        WorkloadReason.IDEMPOTENCY_KEY_CONFLICT,
        WorkloadReason.IDEMPOTENCY_KEY_RESERVED,
        WorkloadReason.LEGACY_REQUEST_UNVERIFIABLE,
    },
    HTTPStatus.GONE: {WorkloadReason.TASK_DETAILS_EXPIRED},
    HTTPStatus.REQUEST_ENTITY_TOO_LARGE: {
        WorkloadReason.API_CAPACITY_INPUT_BYTES,
        WorkloadReason.API_CAPACITY_CANDIDATES,
        WorkloadReason.API_CAPACITY_SOURCE_BYTES,
        WorkloadReason.API_CAPACITY_OUTPUT_BYTES,
    },
    HTTPStatus.UNPROCESSABLE_ENTITY: {WorkloadReason.API_CAPACITY_DEADLINE_EXCEEDED},
    HTTPStatus.TOO_MANY_REQUESTS: {
        WorkloadReason.API_CAPACITY_DEPLOYMENT,
        WorkloadReason.API_CAPACITY_PRINCIPAL,
        WorkloadReason.TASK_CAPACITY_DEPLOYMENT,
        WorkloadReason.TASK_CAPACITY_PRINCIPAL,
        WorkloadReason.TASK_CAPACITY_KIND,
        WorkloadReason.TASK_CAPACITY_PRINCIPAL_KIND,
        WorkloadReason.TASK_CAPACITY_COLLECTION,
        WorkloadReason.TASK_CAPACITY_INTERNAL,
        WorkloadReason.TASK_CAPACITY_RESIDENT_BYTES,
        WorkloadReason.TASK_CAPACITY_CUMULATIVE_WORK,
    },
    HTTPStatus.SERVICE_UNAVAILABLE: {
        WorkloadReason.API_CAPACITY_IDENTITY_UNAVAILABLE,
        WorkloadReason.API_CAPACITY_RECONCILIATION_REQUIRED,
        WorkloadReason.TASK_CAPACITY_IDENTITY_UNAVAILABLE,
        WorkloadReason.TASK_CAPACITY_RECONCILIATION_REQUIRED,
    },
}


class ArtifactIntegrityError(HubuumError):
    """The response was incomplete or failed integrity checks."""


class TaskIdentityError(HubuumError):
    """The numeric task ID no longer resolves to the expected task."""

    def __init__(self, task_id: int | None, task_identity: UUID | None) -> None:
        super().__init__(
            "no unique visible task matches the expected task reference"
            if task_id is None
            else f"task {task_id} no longer matches the expected task reference"
        )
        self.task_id = task_id
        self.task_identity = task_identity


class TaskTimeoutError(HubuumError, TimeoutError):
    """The local wait ended. Use the saved reference to inspect the task."""

    def __init__(self, task_id: int | None, task_identity: UUID | None, seconds: float) -> None:
        label = "task" if task_id is None else f"task {task_id}"
        super().__init__(f"{label} did not finish within {seconds} seconds")
        self.task_id = task_id
        self.task_identity = task_identity


class ResultCardinalityError(HubuumError):
    """A query expected exactly one result but returned another cardinality."""


@dataclass(eq=False, frozen=True, slots=True)
class TaskUnsuccessfulError(HubuumError):
    """A task reached a terminal state that does not represent full success.

    Only the task ID and status are retained. In particular, the server's task
    summary is excluded because it can contain details derived from submitted
    data.
    """

    task_id: int
    status: str

    def __str__(self) -> str:
        return f"task {self.task_id} finished with status {self.status}"


class SessionExpiredError(HubuumError):
    """An interactive session is no longer usable; authenticate again."""


class AuthenticationInteractionError(HubuumError):
    """An invalid, expired, terminal or prematurely polled interaction."""


class ConfigurationError(HubuumError, ValueError):
    """Raised when client configuration is unsafe or invalid."""


@dataclass(eq=False)
class TransportError(HubuumError):
    """A request failed before completion. A polling failure retains its task reference."""

    method: str
    url: str
    reason: str
    task_id: int | None = None
    task_identity: UUID | None = field(default=None, repr=False)

    def __str__(self) -> str:
        return f"{self.method} {self.url} failed: {self.reason}"


@dataclass(eq=False)
class DecodeError(HubuumError):
    """The server returned a successful response with an unexpected body."""

    method: str
    url: str
    status_code: int
    reason: str

    def __str__(self) -> str:
        return (
            f"{self.method} {self.url} returned an invalid response "
            f"({self.status_code}): {self.reason}"
        )


@dataclass(eq=False)
class APIError(HubuumError):
    """A non-successful Hubuum API response.

    The access token and request body are intentionally never retained.
    """

    method: str
    url: str
    status_code: int
    error: str | None = None
    message: str | None = None
    response_body: Any = None
    request_id: str | None = None
    reason: str | None = None
    correlation_id: str | None = None
    retryable: bool | None = None
    retry_after: float | None = None

    @property
    def workload_reason(self) -> WorkloadReason | None:
        """Recognize only documented status/reason pairs. The raw reason remains available."""
        if self.reason and self.reason in _WORKLOAD_REASONS.get(self.status_code, set()):
            return WorkloadReason(self.reason)
        return None

    @property
    def expired_task_receipt(self) -> ExpiredTaskReceipt | None:
        if self.workload_reason is not WorkloadReason.TASK_DETAILS_EXPIRED:
            return None
        try:
            return ExpiredTaskReceipt.model_validate(self.response_body)
        except ValidationError:
            return None

    def __str__(self) -> str:
        detail = self.message or self.error or "request failed"
        request_id = f" [request_id={self.request_id}]" if self.request_id else ""
        return f"{self.method} {self.url} returned {self.status_code}: {detail}{request_id}"


class AuthenticationError(APIError):
    """Authentication is missing or was rejected."""


class PermissionDeniedError(APIError):
    """The authenticated principal cannot perform the operation."""


class ReauthenticationRequiredError(PermissionDeniedError):
    """Obtain fresh, operation-bound password approval before retrying."""


class NotFoundError(APIError):
    """The requested resource does not exist or is not visible."""


class ConflictError(APIError):
    """The operation conflicts with existing server state."""


class PreconditionFailedError(APIError):
    """A conditional mutation used a stale resource validator."""


class RateLimitError(APIError):
    """The server rejected the request because a rate limit was exceeded."""
