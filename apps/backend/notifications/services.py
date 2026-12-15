from __future__ import annotations

import json

from django.db import transaction
from django.db.models import F
from django.utils import timezone

from core.crypto import decrypt_text, stable_hash
from core.models import OutboxEvent
from iam.models import OtpChallenge

from .models import NotificationDelivery, NotificationTemplate
from .providers import DeliveryRequest, configured_provider


def dispatch_otp_event(event: OutboxEvent) -> NotificationDelivery:
    try:
        with transaction.atomic():
            locked = OutboxEvent.objects.select_for_update().get(pk=event.pk)
            if locked.status == OutboxEvent.Status.PUBLISHED:
                existing = NotificationDelivery.objects.filter(
                    provider_message_id__startswith="sandbox-",
                    destination_hash=locked.payload.get("destination_hash", ""),
                ).first()
                if existing:
                    return existing
                raise ValueError("Published OTP event has no delivery record")
            locked.status = OutboxEvent.Status.PROCESSING
            locked.attempts += 1
            locked.save(update_fields=("status", "attempts"))
            envelope = json.loads(decrypt_text(locked.payload["delivery_envelope"]))
            challenge = OtpChallenge.objects.select_related("user").get(
                pk=locked.payload["challenge_id"]
            )
            template = NotificationTemplate.objects.get(
                code="identity_otp",
                channel="email" if challenge.kind == "email" else "sms",
                locale="fa-IR",
                active=True,
            )
            rendered = template.body.replace("{{code}}", envelope["code"])
            provider = configured_provider()
            provider_message_id = provider.send(
                DeliveryRequest(
                    channel=template.channel,
                    destination=envelope["destination"],
                    subject=template.subject,
                    body=rendered,
                    idempotency_key=str(locked.id),
                )
            )
            destination_hash = stable_hash(envelope["destination"], purpose="notification")
            delivery = NotificationDelivery.objects.create(
                user=challenge.user,
                template=template,
                channel=template.channel,
                provider=provider.name,
                provider_message_id=provider_message_id,
                destination_hash=destination_hash,
                status=NotificationDelivery.Status.SENT,
                attempt_count=1,
            )
            locked.payload = {
                "challenge_id": locked.payload["challenge_id"],
                "kind": locked.payload["kind"],
                "destination_hash": destination_hash,
            }
            locked.status = OutboxEvent.Status.PUBLISHED
            locked.published_at = timezone.now()
            locked.last_error = ""
            locked.save(update_fields=("payload", "status", "published_at", "last_error"))
            return delivery
    except Exception as exc:
        OutboxEvent.objects.filter(pk=event.pk).update(
            status=OutboxEvent.Status.FAILED,
            attempts=F("attempts") + 1,
            last_error=type(exc).__name__,
        )
        raise


def dispatch_pending(*, limit: int = 100) -> dict[str, int]:
    events = OutboxEvent.objects.filter(
        event_type="identity.otp_requested",
        status__in=(OutboxEvent.Status.PENDING, OutboxEvent.Status.FAILED),
    ).order_by("created_at")[:limit]
    counts = {"sent": 0, "failed": 0}
    for event in events:
        try:
            dispatch_otp_event(event)
            counts["sent"] += 1
        except Exception:
            counts["failed"] += 1
    return counts
