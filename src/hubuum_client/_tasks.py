"""Shared task identity checks, resumption and polling policy."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from math import isfinite
from random import SystemRandom
from time import monotonic
from uuid import UUID

from .errors import ConfigurationError, TaskIdentityError, TaskTimeoutError, TransportError
from .models import LifecycleAvailability, LifecycleCapabilities, Task
from .query import TaskQuery


def identity_headers(capabilities: LifecycleCapabilities, identity: UUID) -> dict[str, str]:
    if capabilities.task_identity_precondition is not LifecycleAvailability.AVAILABLE:
        raise ConfigurationError("Server does not advertise the task identity precondition")
    return {"X-Hubuum-Expected-Task-Identity": str(identity)}


def discovery_query(identity: UUID) -> TaskQuery:
    return TaskQuery(task_identity=identity).limit(1).include_total(False)


def discovered_task(tasks: list[Task], identity: UUID) -> Task:
    if len(tasks) != 1 or tasks[0].task_identity != identity:
        raise TaskIdentityError(None, identity)
    return tasks[0]


@contextmanager
def task_reference(task_id: int | UUID, identity: UUID | None) -> Iterator[None]:
    """Retain the last trusted reference when a poll or download is interrupted."""
    try:
        yield
    except TransportError as error:
        error.task_id = None if isinstance(task_id, UUID) else task_id
        error.task_identity = task_id if isinstance(task_id, UUID) else identity
        raise


def validate_polling(
    timeout_seconds: float, poll_interval: float, max_poll_interval: float | None = None
) -> None:
    if not isfinite(timeout_seconds) or timeout_seconds < 0:
        raise ValueError("timeout_seconds must be finite and non-negative")
    if not isfinite(poll_interval) or poll_interval <= 0:
        raise ValueError("poll_interval must be finite and greater than 0")
    if max_poll_interval is not None and (
        not isfinite(max_poll_interval) or max_poll_interval < poll_interval
    ):
        raise ValueError("max_poll_interval must be finite and at least poll_interval")


def _progress(task: Task) -> tuple[object, ...]:
    progress = task.progress
    observation = progress.observation
    # A lease renewal alone can change updated_at.
    return (
        task.status,
        task.cancel_requested_at,
        progress.total_items,
        progress.processed_items,
        progress.success_items,
        progress.failed_items,
        observation.phase if observation else None,
        observation.wait_reason if observation else None,
        observation.wait_operation if observation else None,
    )


class TaskWait:
    """One wait budget, including UUID discovery and every subsequent status request."""

    def __init__(
        self,
        task_id: int | UUID,
        task_identity: UUID | None,
        timeout_seconds: float,
        poll_interval: float,
        max_poll_interval: float | None,
    ) -> None:
        validate_polling(timeout_seconds, poll_interval, max_poll_interval)
        if isinstance(task_id, UUID):
            if task_identity is not None and task_identity != task_id:
                raise ValueError("conflicting task identities")
            task_identity = task_id
        self.task_id = task_id
        self.identity = task_identity
        self._seconds = timeout_seconds
        self._deadline = monotonic() + timeout_seconds
        self._initial = self._interval = poll_interval
        self._maximum = max_poll_interval
        self._previous: tuple[object, ...] | None = None

    def timeout_error(self) -> TaskTimeoutError:
        numeric = None if isinstance(self.task_id, UUID) else self.task_id
        return TaskTimeoutError(numeric, self.identity, self._seconds)

    def remaining(self) -> float:
        remaining = self._deadline - monotonic()
        if remaining <= 0:
            raise self.timeout_error()
        return remaining

    def observe(self, task: Task) -> float | None:
        """Bind a visible match and return the next delay, or None for completion."""
        if isinstance(self.task_id, int) and (
            task.id != self.task_id
            or (self.identity is not None and task.task_identity != self.identity)
        ):
            raise TaskIdentityError(self.task_id, self.identity)
        self.task_id = task.id
        self.identity = task.task_identity
        if task.status.terminal:
            if self._seconds:
                self.remaining()
            return None
        remaining = self.remaining()
        if self._maximum is None:
            return min(self._initial, remaining)
        current = _progress(task)
        self._interval = (
            min(self._interval * 2, self._maximum) if current == self._previous else self._initial
        )
        self._previous = current
        # Jitter even at the cap, while respecting the caller's maximum.
        delay = SystemRandom().uniform(
            self._interval * 0.9, min(self._maximum, self._interval * 1.1)
        )
        return min(delay, remaining)
