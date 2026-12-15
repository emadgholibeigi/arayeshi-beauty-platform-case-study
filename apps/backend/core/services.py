from __future__ import annotations

from collections.abc import Callable
from datetime import timedelta
from typing import Any, TypeVar

from django.db import transaction
from django.utils import timezone

from .crypto import redact, request_hash
from .models import AuditEvent, IdempotencyRecord, OutboxEvent

T = TypeVar("T")


def audit(
    *,
    actor: Any,
    action: str,
    resource_type: str,
    resource_id: str = "",
    request: Any = None,
    reason: str = "",
    metadata: dict[str, Any] | None = None,
    outcome: str = "success",
) -> AuditEvent:
    correlation_id = getattr(request, "correlation_id", "") if request else ""
    session_id = getattr(getattr(request, "auth", None), "id", None) if request else None
    return AuditEvent.objects.create(
        actor=actor if getattr(actor, "is_authenticated", False) else None,
        session_id=session_id,
        action=action,
        resource_type=resource_type,
        resource_id=resource_id,
        outcome=outcome,
        reason=reason,
        correlation_id=correlation_id,
        metadata=redact(metadata or {}),
    )


def enqueue_event(
    *,
    event_type: str,
    aggregate_type: str,
    aggregate_id: str,
    deduplication_key: str,
    payload: dict[str, Any],
    correlation_id: str = "",
) -> OutboxEvent:
    event, _ = OutboxEvent.objects.get_or_create(
        deduplication_key=deduplication_key,
        defaults={
            "event_type": event_type,
            "aggregate_type": aggregate_type,
            "aggregate_id": aggregate_id,
            "payload": redact(payload),
            "correlation_id": correlation_id,
        },
    )
    return event


class IdempotencyConflict(ValueError):
    pass


def run_idempotent(
    *,
    user: Any,
    key: str,
    scope: str,
    payload: Any,
    operation: Callable[[], tuple[int, dict[str, Any]]],
) -> tuple[int, dict[str, Any], bool]:
    digest = request_hash(payload)
    with transaction.atomic():
        record = (
            IdempotencyRecord.objects.select_for_update()
            .filter(user=user, key=key, scope=scope)
            .first()
        )
        if record:
            if record.request_hash != digest:
                raise IdempotencyConflict("Idempotency key was reused with a different request")
            if record.status == IdempotencyRecord.Status.COMPLETED:
                return record.response_status or 200, record.response_body or {}, True
            raise IdempotencyConflict("Request with this idempotency key is still processing")
        record = IdempotencyRecord.objects.create(
            user=user,
            key=key,
            scope=scope,
            request_hash=digest,
            expires_at=timezone.now() + timedelta(hours=24),
        )
        status_code, body = operation()
        record.status = IdempotencyRecord.Status.COMPLETED
        record.response_status = status_code
        record.response_body = body
        record.save(update_fields=("status", "response_status", "response_body"))
        return status_code, body, False
