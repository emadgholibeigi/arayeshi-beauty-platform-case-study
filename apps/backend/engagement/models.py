from __future__ import annotations

import uuid
from typing import Any

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from django.utils import timezone

from catalog.models import SKU, MediaAsset, Product, RecallNotice, TimestampedModel
from commerce.models import Order, OrderLine
from marketplace.models import Seller
from operations.models import Routine


class Review(TimestampedModel):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending moderation"
        PUBLISHED = "published", "Published"
        REJECTED = "rejected", "Rejected"
        HIDDEN = "hidden", "Hidden"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="reviews", on_delete=models.PROTECT
    )
    product = models.ForeignKey(Product, related_name="reviews", on_delete=models.PROTECT)
    sku = models.ForeignKey(
        SKU, null=True, blank=True, related_name="reviews", on_delete=models.PROTECT
    )
    order_line = models.ForeignKey(OrderLine, null=True, blank=True, on_delete=models.PROTECT)
    rating = models.PositiveSmallIntegerField()
    dimensions = models.JSONField(default=dict)
    body = models.TextField()
    usage_days = models.PositiveIntegerField(default=0)
    self_reported_context = models.JSONField(default=dict)
    verified_purchase = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    moderation_labels = models.JSONField(default=list)
    helpful_count = models.PositiveIntegerField(default=0)
    published_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ("-created_at",)
        constraints = [
            models.CheckConstraint(
                condition=Q(rating__gte=1, rating__lte=5), name="engagement_review_rating"
            ),
            models.UniqueConstraint(
                fields=("user", "product", "order_line"), name="engagement_review_purchase_unique"
            ),
            models.UniqueConstraint(
                fields=("user", "product"),
                condition=Q(order_line__isnull=True),
                name="engagement_review_unverified_unique",
            ),
        ]


class ReviewMedia(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    review = models.ForeignKey(Review, related_name="media", on_delete=models.CASCADE)
    asset = models.ForeignKey(MediaAsset, on_delete=models.PROTECT)
    alt_text = models.CharField(max_length=300)
    moderation_status = models.CharField(max_length=20, default="pending")


class ModerationDecision(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    review = models.ForeignKey(Review, related_name="moderation_history", on_delete=models.PROTECT)
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    action = models.CharField(max_length=24)
    reason_codes = models.JSONField(default=list)
    note_redacted = models.CharField(max_length=500, blank=True)
    automated = models.BooleanField(default=False)
    policy_version = models.CharField(max_length=40)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and ModerationDecision.objects.filter(pk=self.pk).exists():
            raise ValueError("Moderation decisions are immutable")
        super().save(*args, **kwargs)

    def delete(self, *args: Any, **kwargs: Any) -> tuple[int, dict[str, int]]:
        raise ValueError("Moderation decisions cannot be deleted")


class ReviewVote(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    review = models.ForeignKey(Review, related_name="votes", on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    helpful = models.BooleanField(default=True)
    risk_fingerprint_hash = models.CharField(max_length=64, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("review", "user"), name="engagement_review_vote_unique")
        ]


class ReviewReport(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    review = models.ForeignKey(Review, related_name="reports", on_delete=models.PROTECT)
    reporter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    reason_code = models.CharField(max_length=60)
    details_redacted = models.CharField(max_length=500, blank=True)
    status = models.CharField(max_length=20, default="open")
    resolved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="resolved_review_reports",
        on_delete=models.SET_NULL,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("review", "reporter"), name="engagement_review_report_unique"
            )
        ]


class ReviewAppeal(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    review = models.ForeignKey(Review, related_name="appeals", on_delete=models.PROTECT)
    appellant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    reason_redacted = models.CharField(max_length=1000)
    status = models.CharField(max_length=20, default="submitted")
    decision_reason = models.CharField(max_length=500, blank=True)


class ReviewResponse(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    review = models.ForeignKey(Review, related_name="responses", on_delete=models.PROTECT)
    seller = models.ForeignKey(Seller, related_name="review_responses", on_delete=models.PROTECT)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    body = models.TextField()
    status = models.CharField(max_length=20, default="pending")
    published_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("review", "seller"), name="engagement_review_response_unique"
            )
        ]


class ProductQuestion(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, related_name="questions", on_delete=models.PROTECT)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    body = models.TextField()
    status = models.CharField(max_length=20, default="pending")
    published_at = models.DateTimeField(null=True, blank=True)


class ProductAnswer(TimestampedModel):
    class Identity(models.TextChoices):
        CUSTOMER = "customer", "Customer"
        SELLER = "seller", "Seller"
        EXPERT = "expert", "Expert"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    question = models.ForeignKey(ProductQuestion, related_name="answers", on_delete=models.PROTECT)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    identity_label = models.CharField(max_length=20, choices=Identity.choices)
    seller = models.ForeignKey(Seller, null=True, blank=True, on_delete=models.PROTECT)
    body = models.TextField()
    citations = models.JSONField(default=list)
    status = models.CharField(max_length=20, default="pending")
    published_at = models.DateTimeField(null=True, blank=True)


class VisualCalibration(TimestampedModel):
    class Mode(models.TextChoices):
        TRY_ON = "try_on", "Virtual try-on"
        SHADE_MATCH = "shade_match", "Shade match"
        OCR = "ocr", "OCR"
        VISUAL_SEARCH = "visual_search", "Visual search"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sku = models.ForeignKey(SKU, related_name="visual_calibrations", on_delete=models.PROTECT)
    mode = models.CharField(max_length=24, choices=Mode.choices)
    calibration = models.JSONField(default=dict)
    source_reference = models.CharField(max_length=300)
    license_reference = models.CharField(max_length=200)
    bias_evaluation = models.JSONField(default=dict)
    status = models.CharField(max_length=20, default="draft")
    validated_at = models.DateTimeField(null=True, blank=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("sku", "mode"), name="engagement_visual_calibration_unique"
            )
        ]


class VisualSession(TimestampedModel):
    class ProcessingMode(models.TextChoices):
        ON_DEVICE = "on_device", "On device"
        CLOUD = "cloud", "Cloud with explicit consent"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.CASCADE
    )
    mode = models.CharField(max_length=24)
    processing_mode = models.CharField(
        max_length=20, choices=ProcessingMode.choices, default=ProcessingMode.ON_DEVICE
    )
    consent_id = models.UUIDField(null=True, blank=True)
    raw_asset_retained = models.BooleanField(default=False)
    beautification_enabled = models.BooleanField(default=False)
    status = models.CharField(max_length=20, default="active")
    expires_at = models.DateTimeField()
    deleted_at = models.DateTimeField(null=True, blank=True)

    def clean(self) -> None:
        if self.processing_mode == self.ProcessingMode.CLOUD and self.consent_id is None:
            raise ValidationError("Cloud visual processing requires explicit consent")
        if self.raw_asset_retained and self.consent_id is None:
            raise ValidationError("Retaining a visual asset requires explicit consent")


class VisualMatch(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    session = models.ForeignKey(VisualSession, related_name="matches", on_delete=models.CASCADE)
    sku = models.ForeignKey(SKU, on_delete=models.PROTECT)
    confidence = models.DecimalField(max_digits=5, decimal_places=4)
    evidence = models.JSONField(default=dict)
    source_reference = models.CharField(max_length=300)
    disclaimer = models.CharField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(confidence__gte=0, confidence__lte=1),
                name="engagement_visual_confidence",
            )
        ]


class SavedLook(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="saved_looks", on_delete=models.CASCADE
    )
    sku = models.ForeignKey(SKU, on_delete=models.PROTECT)
    title = models.CharField(max_length=120)
    visibility = models.CharField(max_length=20, default="private")
    rendering_metadata = models.JSONField(default=dict)
    share_token_hash = models.CharField(max_length=64, blank=True)


class CareReminder(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="care_reminders", on_delete=models.CASCADE
    )
    routine = models.ForeignKey(Routine, null=True, blank=True, on_delete=models.CASCADE)
    sku = models.ForeignKey(SKU, null=True, blank=True, on_delete=models.PROTECT)
    kind = models.CharField(max_length=24)
    schedule = models.JSONField(default=dict)
    channel = models.CharField(max_length=20, default="in_app")
    consent_id = models.UUIDField()
    active = models.BooleanField(default=True)
    next_run_at = models.DateTimeField(null=True, blank=True)
    stopped_at = models.DateTimeField(null=True, blank=True)


class ExperienceLog(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="experience_logs", on_delete=models.PROTECT
    )
    sku = models.ForeignKey(SKU, on_delete=models.PROTECT)
    order_line = models.ForeignKey(OrderLine, null=True, blank=True, on_delete=models.PROTECT)
    routine = models.ForeignKey(Routine, null=True, blank=True, on_delete=models.SET_NULL)
    kind = models.CharField(max_length=32)
    severity = models.CharField(max_length=20, default="low")
    notes_encrypted = models.TextField(blank=True)
    consent_id = models.UUIDField()
    safety_case_id = models.UUIDField(null=True, blank=True)


class ReplenishmentEstimate(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="replenishment_estimates", on_delete=models.CASCADE
    )
    sku = models.ForeignKey(SKU, on_delete=models.PROTECT)
    source_order = models.ForeignKey(Order, null=True, blank=True, on_delete=models.PROTECT)
    estimated_for = models.DateField()
    assumptions = models.JSONField(default=dict)
    active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("user", "sku"), name="engagement_replenishment_unique")
        ]


class RecallAcknowledgement(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    recall = models.ForeignKey(
        RecallNotice, related_name="acknowledgements", on_delete=models.PROTECT
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    order_line = models.ForeignKey(OrderLine, on_delete=models.PROTECT)
    notification_channels = models.JSONField(default=list)
    received_at = models.DateTimeField(null=True, blank=True)
    acknowledged_at = models.DateTimeField(null=True, blank=True)
    selected_action = models.CharField(max_length=32, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("recall", "user", "order_line"), name="engagement_recall_ack_unique"
            )
        ]


class DeliveryChangeRequest(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    order = models.ForeignKey(
        Order, related_name="delivery_change_requests", on_delete=models.PROTECT
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    change_type = models.CharField(max_length=24)
    requested_payload_encrypted = models.TextField()
    impact = models.JSONField(default=dict)
    status = models.CharField(max_length=20, default="submitted")
    step_up_verified_at = models.DateTimeField(null=True, blank=True)


class FeedbackCase(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    source = models.CharField(max_length=32)
    category = models.CharField(max_length=60)
    normalized_key = models.CharField(max_length=500, db_index=True)
    body_encrypted = models.TextField()
    body_redacted = models.TextField()
    severity = models.CharField(max_length=20, default="normal")
    segment = models.CharField(max_length=60, blank=True)
    frequency = models.PositiveIntegerField(default=1)
    evidence = models.JSONField(default=list)
    status = models.CharField(max_length=24, default="submitted")
    duplicate_of = models.ForeignKey("self", null=True, blank=True, on_delete=models.PROTECT)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="owned_feedback_cases",
        on_delete=models.SET_NULL,
    )
    decision = models.CharField(max_length=500, blank=True)
    review_due_at = models.DateTimeField()


class ResearchStudy(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=80, unique=True)
    title = models.CharField(max_length=240)
    hypothesis = models.TextField()
    segments = models.JSONField(default=list)
    accessibility_criteria = models.JSONField(default=list)
    consent_document_version = models.CharField(max_length=40)
    status = models.CharField(max_length=20, default="draft")
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)


class ResearchSession(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    study = models.ForeignKey(ResearchStudy, related_name="sessions", on_delete=models.PROTECT)
    participant_hash = models.CharField(max_length=64)
    consent_evidence = models.JSONField(default=dict)
    diversity_dimensions = models.JSONField(default=dict)
    findings_redacted = models.JSONField(default=list)
    evidence_references = models.JSONField(default=list)
    conducted_at = models.DateTimeField(default=timezone.now)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("study", "participant_hash"), name="engagement_research_participant_unique"
            )
        ]
