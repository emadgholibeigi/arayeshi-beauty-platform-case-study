import uuid

from django.conf import settings
from django.db import models


class NotificationPreference(models.Model):
    class Channel(models.TextChoices):
        EMAIL = "email", "Email"
        SMS = "sms", "SMS"
        PUSH = "push", "Push"
        IN_APP = "in_app", "In-app"
        TELEGRAM = "telegram", "Telegram"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="notification_preferences", on_delete=models.CASCADE
    )
    purpose = models.CharField(max_length=64)
    channel = models.CharField(max_length=16, choices=Channel.choices)
    enabled = models.BooleanField(default=True)
    quiet_hours = models.JSONField(default=dict)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "purpose", "channel"), name="notifications_preference_unique"
            )
        ]


class NotificationTemplate(models.Model):
    code = models.CharField(max_length=100)
    channel = models.CharField(max_length=16, choices=NotificationPreference.Channel.choices)
    locale = models.CharField(max_length=10, default="fa-IR")
    version = models.PositiveIntegerField(default=1)
    subject = models.CharField(max_length=180, blank=True)
    body = models.TextField()
    required_variables = models.JSONField(default=list)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("code", "channel", "locale", "version"),
                name="notifications_template_unique",
            )
        ]


class NotificationDelivery(models.Model):
    class Status(models.TextChoices):
        QUEUED = "queued", "Queued"
        SENT = "sent", "Sent"
        DELIVERED = "delivered", "Delivered"
        FAILED = "failed", "Failed"
        SUPPRESSED = "suppressed", "Suppressed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="notification_deliveries",
        on_delete=models.CASCADE,
    )
    template = models.ForeignKey(NotificationTemplate, on_delete=models.PROTECT)
    channel = models.CharField(max_length=16, choices=NotificationPreference.Channel.choices)
    provider = models.CharField(max_length=60)
    provider_message_id = models.CharField(max_length=160, blank=True)
    destination_hash = models.CharField(max_length=64)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.QUEUED)
    attempt_count = models.PositiveSmallIntegerField(default=0)
    last_error_code = models.CharField(max_length=80, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
