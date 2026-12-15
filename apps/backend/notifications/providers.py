from __future__ import annotations

import hashlib
import json
import urllib.error
import urllib.parse
import urllib.request
import uuid
from dataclasses import dataclass
from typing import Protocol

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured


@dataclass(frozen=True)
class DeliveryRequest:
    channel: str
    destination: str
    subject: str
    body: str
    idempotency_key: str = ""


class NotificationProvider(Protocol):
    name: str

    def send(self, request: DeliveryRequest) -> str: ...


class SandboxProvider:
    """Non-delivering provider for local/test use; never logs message contents."""

    name = "sandbox"

    def send(self, request: DeliveryRequest) -> str:
        return (
            f"sandbox-{request.idempotency_key}"
            if request.idempotency_key
            else f"sandbox-{uuid.uuid4()}"
        )


class KavenegarProvider:
    """Minimal REST adapter. API keys and destinations are never logged."""

    name = "kavenegar"

    def __init__(self) -> None:
        self.api_key = str(settings.KAVENEGAR_API_KEY).strip()
        self.sender = str(settings.KAVENEGAR_SENDER).strip()
        if not self.api_key:
            raise ImproperlyConfigured("KAVENEGAR_API_KEY is required")

    def send(self, request: DeliveryRequest) -> str:
        if request.channel != "sms":
            raise ImproperlyConfigured("Kavenegar adapter only supports SMS")
        source = request.idempotency_key or str(uuid.uuid4())
        local_id = int(hashlib.sha256(source.encode()).hexdigest()[:15], 16)
        payload = {
            "receptor": request.destination,
            "message": request.body,
            "localid": str(local_id),
        }
        if self.sender:
            payload["sender"] = self.sender
        url = (
            f"https://api.kavenegar.com/v1/{self.api_key}/sms/send.json?"
            f"{urllib.parse.urlencode(payload)}"
        )
        try:
            with urllib.request.urlopen(url, timeout=8) as response:  # noqa: S310
                body = json.loads(response.read().decode("utf-8"))
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError) as exc:
            raise RuntimeError("Kavenegar request failed") from exc
        if int((body.get("return") or {}).get("status", 0)) != 200:
            raise RuntimeError("Kavenegar rejected the message")
        entries = body.get("entries") or []
        entry = entries[0] if isinstance(entries, list) and entries else entries
        message_id = str((entry or {}).get("messageid", ""))
        if not message_id:
            raise RuntimeError("Kavenegar response did not include a message ID")
        return message_id

    def delivery_status(self, provider_message_id: str) -> str:
        query = urllib.parse.urlencode({"messageid": provider_message_id})
        url = f"https://api.kavenegar.com/v1/{self.api_key}/sms/status.json?{query}"
        try:
            with urllib.request.urlopen(url, timeout=8) as response:  # noqa: S310
                body = json.loads(response.read().decode("utf-8"))
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError) as exc:
            raise RuntimeError("Kavenegar status request failed") from exc
        entries = body.get("entries") or []
        entry = entries[0] if isinstance(entries, list) and entries else entries
        status_code = int((entry or {}).get("status", 0))
        if status_code in {10}:
            return "delivered"
        if status_code in {1, 2, 4, 5}:
            return "sent"
        if status_code:
            return "failed"
        return "unknown"


def configured_provider() -> NotificationProvider:
    if settings.NOTIFICATION_PROVIDER == "sandbox":
        return SandboxProvider()
    if settings.NOTIFICATION_PROVIDER == "kavenegar":
        return KavenegarProvider()
    raise ImproperlyConfigured(
        "Notification provider adapter is not configured for this environment"
    )
