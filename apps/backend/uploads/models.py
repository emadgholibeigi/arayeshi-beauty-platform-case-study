import uuid

from django.conf import settings
from django.db import models


def quarantine_path(instance: "QuarantinedUpload", filename: str) -> str:
    suffix = filename.rsplit(".", 1)[-1].lower() if "." in filename else "bin"
    return f"quarantine/{instance.owner_id}/{instance.id}.{suffix}"


class QuarantinedUpload(models.Model):
    class Status(models.TextChoices):
        QUARANTINED = "quarantined", "Quarantined"
        SCANNING = "scanning", "Scanning"
        CLEAN = "clean", "Clean"
        REJECTED = "rejected", "Rejected"
        EXPIRED = "expired", "Expired"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="uploads", on_delete=models.CASCADE
    )
    purpose = models.CharField(max_length=60)
    file = models.FileField(upload_to=quarantine_path)
    original_name = models.CharField(max_length=240)
    declared_content_type = models.CharField(max_length=120)
    detected_content_type = models.CharField(max_length=120)
    size_bytes = models.PositiveBigIntegerField()
    sha256 = models.CharField(max_length=64)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.QUARANTINED)
    rejection_reason = models.CharField(max_length=240, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    scanned_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("owner", "sha256", "purpose"), name="uploads_deduplicate"
            )
        ]
