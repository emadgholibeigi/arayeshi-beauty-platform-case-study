from __future__ import annotations

import re
import uuid
from datetime import timedelta
from decimal import Decimal
from typing import Any

from django.db import transaction
from django.db.models import F, Q
from django.utils import timezone

from catalog.models import SKU, Product
from commerce.models import OrderLine
from commerce.services import human_reference
from core.crypto import encrypt_text, stable_hash
from core.services import audit, enqueue_event
from discovery.normalization import normalize_query
from iam.models import Consent
from marketplace.models import SellerMember
from operations.models import SafetyCase

from .models import (
    CareReminder,
    ExperienceLog,
    FeedbackCase,
    ModerationDecision,
    ProductAnswer,
    ProductQuestion,
    Review,
    ReviewAppeal,
    ReviewReport,
    ReviewResponse,
    ReviewVote,
    SavedLook,
    VisualCalibration,
    VisualMatch,
    VisualSession,
)


class EngagementError(ValueError):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


PII_PATTERNS = (
    re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+", re.IGNORECASE),
    re.compile(r"(?<!\d)(?:\+?98|0)?9\d{9}(?!\d)"),
)
MEDICAL_PATTERNS = tuple(
    value.casefold()
    for value in ("تشخیص", "درمان قطعی", "قطع دارو", "نسخه پزشکی", "diagnose", "cure")
)
ADVERTISING_PATTERNS = tuple(
    value.casefold() for value in ("واتساپ", "تلگرام", "خرید مستقیم", "whatsapp", "telegram")
)


def redact_public_text(value: str) -> tuple[str, list[str]]:
    redacted = value.strip()
    labels: list[str] = []
    for pattern in PII_PATTERNS:
        if pattern.search(redacted):
            labels.append("pii")
            redacted = pattern.sub("[حذف اطلاعات تماس]", redacted)
    folded = redacted.casefold()
    if any(pattern in folded for pattern in MEDICAL_PATTERNS):
        labels.append("medical_claim")
    if any(pattern in folded for pattern in ADVERTISING_PATTERNS):
        labels.append("off_platform_advertising")
    return redacted, sorted(set(labels))


def _active_consent(*, user: Any, consent_id: Any, purposes: set[str]) -> Consent:
    consent = (
        Consent.objects.select_related("document")
        .filter(pk=consent_id, user=user, withdrawn_at__isnull=True)
        .first()
    )
    if consent is None:
        raise EngagementError("consent_required", "Active consent is required")
    if consent.document.purpose not in purposes:
        raise EngagementError("consent_purpose", "Consent does not cover this processing purpose")
    return consent


@transaction.atomic
def submit_review(
    *,
    user: Any,
    product: Product,
    sku: SKU | None,
    order_line: OrderLine | None,
    rating: int,
    dimensions: dict[str, Any],
    body: str,
    usage_days: int,
    self_reported_context: dict[str, Any],
) -> Review:
    if not 1 <= rating <= 5:
        raise EngagementError("rating_invalid", "Rating must be between 1 and 5")
    if sku is not None and sku.product_id != product.id:
        raise EngagementError("sku_product_mismatch", "SKU does not belong to the product")
    verified = False
    if order_line is not None:
        if order_line.seller_order.order.user_id != user.id:
            raise EngagementError("purchase_scope", "Order line was not found")
        if order_line.sku.product_id != product.id:
            raise EngagementError("purchase_product_mismatch", "Purchase does not match product")
        sku = order_line.sku
        verified = True
    clean_body, labels = redact_public_text(body)
    if len(clean_body) < 3:
        raise EngagementError("review_body", "Review body is too short")
    review = Review.objects.create(
        user=user,
        product=product,
        sku=sku,
        order_line=order_line,
        rating=rating,
        dimensions=dimensions,
        body=clean_body,
        usage_days=usage_days,
        self_reported_context=self_reported_context,
        verified_purchase=verified,
        moderation_labels=labels,
    )
    ModerationDecision.objects.create(
        review=review,
        action="queue",
        reason_codes=labels or ["human_review_required"],
        note_redacted="Automated pre-moderation completed",
        automated=True,
        policy_version="ugc-1.0",
    )
    enqueue_event(
        event_type="ugc.review_submitted",
        aggregate_type="review",
        aggregate_id=str(review.id),
        deduplication_key=f"review-submitted:{review.id}",
        payload={"product_id": str(product.id), "labels": labels, "verified": verified},
    )
    return review


@transaction.atomic
def moderate_review(
    *, review: Review, actor: Any, action: str, reason_codes: list[str], note: str
) -> Review:
    if action not in {"publish", "reject", "hide", "restore"}:
        raise EngagementError("moderation_action", "Moderation action is invalid")
    review = Review.objects.select_for_update().get(pk=review.pk)
    if review.user_id == actor.id:
        raise EngagementError("moderation_self_review", "Author cannot moderate own review")
    statuses = {
        "publish": Review.Status.PUBLISHED,
        "restore": Review.Status.PUBLISHED,
        "reject": Review.Status.REJECTED,
        "hide": Review.Status.HIDDEN,
    }
    review.status = statuses[action]
    review.published_at = timezone.now() if review.status == Review.Status.PUBLISHED else None
    review.save(update_fields=("status", "published_at", "updated_at"))
    redacted_note, _ = redact_public_text(note)
    ModerationDecision.objects.create(
        review=review,
        actor=actor,
        action=action,
        reason_codes=reason_codes,
        note_redacted=redacted_note,
        policy_version="ugc-1.0",
    )
    audit(
        actor=actor,
        action=f"ugc.review.{action}",
        resource_type="review",
        resource_id=str(review.id),
        reason=redacted_note,
        metadata={"reason_codes": reason_codes},
    )
    return review


@transaction.atomic
def vote_review(*, review: Review, user: Any, helpful: bool, fingerprint: str = "") -> Review:
    if review.user_id == user.id:
        raise EngagementError("self_vote", "Review authors cannot vote on their own review")
    if review.status != Review.Status.PUBLISHED:
        raise EngagementError("review_unavailable", "Review was not found")
    ReviewVote.objects.update_or_create(
        review=review,
        user=user,
        defaults={
            "helpful": helpful,
            "risk_fingerprint_hash": (
                stable_hash(fingerprint, purpose="review-vote") if fingerprint else ""
            ),
        },
    )
    helpful_count = review.votes.filter(helpful=True).count()
    Review.objects.filter(pk=review.pk).update(helpful_count=helpful_count)
    review.helpful_count = helpful_count
    return review


def report_review(*, review: Review, user: Any, reason_code: str, details: str) -> ReviewReport:
    clean_details, _ = redact_public_text(details)
    report, _ = ReviewReport.objects.update_or_create(
        review=review,
        reporter=user,
        defaults={"reason_code": reason_code, "details_redacted": clean_details, "status": "open"},
    )
    return report


def appeal_review(*, review: Review, user: Any, reason: str) -> ReviewAppeal:
    if review.user_id != user.id:
        raise EngagementError("review_scope", "Review was not found")
    clean_reason, _ = redact_public_text(reason)
    return ReviewAppeal.objects.create(review=review, appellant=user, reason_redacted=clean_reason)


def respond_to_review(*, review: Review, user: Any, seller: Any, body: str) -> ReviewResponse:
    if not SellerMember.objects.filter(seller=seller, user=user, active=True).exists():
        raise EngagementError("seller_scope", "Seller was not found")
    order_line = review.order_line
    if order_line is not None and order_line.offer.seller_id != seller.id:
        raise EngagementError("seller_review_scope", "Seller did not fulfill this review")
    clean_body, labels = redact_public_text(body)
    return ReviewResponse.objects.create(
        review=review,
        seller=seller,
        actor=user,
        body=clean_body,
        status="rejected" if labels else "pending",
    )


def submit_question(*, product: Product, user: Any, body: str) -> ProductQuestion:
    clean_body, labels = redact_public_text(body)
    return ProductQuestion.objects.create(
        product=product,
        user=user,
        body=clean_body,
        status="rejected" if labels else "pending",
    )


def submit_answer(
    *,
    question: ProductQuestion,
    user: Any,
    identity_label: str,
    body: str,
    seller: Any = None,
    citations: list[dict[str, Any]] | None = None,
) -> ProductAnswer:
    if identity_label == ProductAnswer.Identity.SELLER:
        if (
            seller is None
            or not SellerMember.objects.filter(seller=seller, user=user, active=True).exists()
        ):
            raise EngagementError("seller_scope", "Seller identity cannot be verified")
    elif identity_label == ProductAnswer.Identity.EXPERT and not getattr(user, "is_staff", False):
        raise EngagementError("expert_scope", "Expert identity cannot be verified")
    elif identity_label not in ProductAnswer.Identity.values:
        raise EngagementError("answer_identity", "Answer identity is invalid")
    clean_body, labels = redact_public_text(body)
    return ProductAnswer.objects.create(
        question=question,
        actor=user,
        identity_label=identity_label,
        seller=seller,
        body=clean_body,
        citations=citations or [],
        status="rejected" if labels else "pending",
    )


@transaction.atomic
def create_visual_session(
    *,
    user: Any,
    mode: str,
    processing_mode: str,
    consent_id: Any = None,
    retain_asset: bool = False,
) -> VisualSession:
    allowed_modes = {"try_on", "shade_match", "barcode", "ocr", "visual_search", "skin_guidance"}
    if mode not in allowed_modes:
        raise EngagementError("visual_mode", "Visual mode is invalid")
    if processing_mode == VisualSession.ProcessingMode.CLOUD or retain_asset:
        _active_consent(user=user, consent_id=consent_id, purposes={"visual_processing"})
    session = VisualSession(
        user=user,
        mode=mode,
        processing_mode=processing_mode,
        consent_id=consent_id,
        raw_asset_retained=retain_asset,
        beautification_enabled=False,
        expires_at=timezone.now() + timedelta(minutes=30),
    )
    session.full_clean()
    session.save()
    return session


@transaction.atomic
def add_visual_match(
    *, session: VisualSession, sku: SKU, confidence: Decimal, evidence: dict[str, Any]
) -> VisualMatch:
    session = VisualSession.objects.select_for_update().get(pk=session.pk)
    if session.deleted_at or session.status != "active" or session.expires_at <= timezone.now():
        raise EngagementError("visual_session_expired", "Visual session has expired")
    mode = session.mode if session.mode in VisualCalibration.Mode.values else "visual_search"
    calibration = (
        VisualCalibration.objects.filter(
            sku=sku, mode=mode, status="validated", validated_at__isnull=False
        )
        .filter(Q(expires_at__isnull=True) | Q(expires_at__gt=timezone.now()))
        .first()
    )
    if calibration is None and session.mode in {"try_on", "shade_match"}:
        raise EngagementError("calibration_required", "A valid calibrated asset is required")
    disclaimer = (
        "نتیجه تخمینی است و نور، نمایشگر و فرمول واقعی می‌تواند رنگ را تغییر دهد."
        if session.mode in {"try_on", "shade_match"}
        else "این تطبیق candidate است و به‌تنهایی اصالت محصول را اثبات نمی‌کند."
    )
    return VisualMatch.objects.create(
        session=session,
        sku=sku,
        confidence=confidence,
        evidence=evidence,
        source_reference=calibration.source_reference if calibration else "catalog-candidate-match",
        disclaimer=disclaimer,
    )


def save_visual_look(*, session: VisualSession, user: Any, sku: SKU, title: str) -> SavedLook:
    if session.user_id != user.id or session.deleted_at:
        raise EngagementError("visual_scope", "Visual session was not found")
    if not session.matches.filter(sku=sku).exists():
        raise EngagementError("visual_match", "SKU was not matched in this session")
    return SavedLook.objects.create(
        user=user,
        sku=sku,
        title=title[:120],
        rendering_metadata={"mode": session.mode, "source_session": str(session.id)},
    )


@transaction.atomic
def delete_visual_session(*, session: VisualSession, user: Any) -> VisualSession:
    if session.user_id != user.id:
        raise EngagementError("visual_scope", "Visual session was not found")
    session.status = "deleted"
    session.raw_asset_retained = False
    session.deleted_at = timezone.now()
    session.save(update_fields=("status", "raw_asset_retained", "deleted_at", "updated_at"))
    return session


def create_care_reminder(
    *,
    user: Any,
    consent_id: Any,
    kind: str,
    schedule: dict[str, Any],
    channel: str,
    routine: Any = None,
    sku: Any = None,
) -> CareReminder:
    _active_consent(user=user, consent_id=consent_id, purposes={"personalization"})
    if kind not in {"morning", "evening", "replenishment", "patch_test"}:
        raise EngagementError("reminder_kind", "Reminder kind is invalid")
    return CareReminder.objects.create(
        user=user,
        routine=routine,
        sku=sku,
        kind=kind,
        schedule=schedule,
        channel=channel,
        consent_id=consent_id,
        next_run_at=timezone.now() + timedelta(days=1),
    )


def stop_care_reminder(*, reminder: CareReminder, user: Any) -> CareReminder:
    if reminder.user_id != user.id:
        raise EngagementError("reminder_scope", "Reminder was not found")
    reminder.active = False
    reminder.stopped_at = timezone.now()
    reminder.save(update_fields=("active", "stopped_at", "updated_at"))
    return reminder


@transaction.atomic
def log_product_experience(
    *,
    user: Any,
    sku: SKU,
    consent_id: Any,
    kind: str,
    severity: str,
    notes: str,
    order_line: OrderLine | None = None,
    routine: Any = None,
) -> ExperienceLog:
    _active_consent(
        user=user,
        consent_id=consent_id,
        purposes={"beauty_profile", "personalization"},
    )
    if order_line is not None and order_line.seller_order.order.user_id != user.id:
        raise EngagementError("purchase_scope", "Order line was not found")
    item = ExperienceLog.objects.create(
        user=user,
        sku=sku,
        order_line=order_line,
        routine=routine,
        kind=kind,
        severity=severity,
        notes_encrypted=encrypt_text(notes),
        consent_id=consent_id,
    )
    if kind in {"adverse_reaction", "safety_concern"} or severity in {"high", "critical"}:
        safety = SafetyCase.objects.create(
            public_number=human_reference("SAFE", uuid.uuid4(), 16),
            user=user,
            sku=sku,
            order_line=order_line,
            kind=kind,
            severity=severity,
            description_encrypted=encrypt_text(notes),
            status="open",
            regulator_due_at=(
                timezone.now() + timedelta(hours=24) if severity == "critical" else None
            ),
        )
        item.safety_case_id = safety.id
        item.save(update_fields=("safety_case_id", "updated_at"))
        enqueue_event(
            event_type="safety.case_opened",
            aggregate_type="safety_case",
            aggregate_id=str(safety.id),
            deduplication_key=f"safety-case:{safety.id}",
            payload={"sku_id": str(sku.id), "severity": severity},
        )
    return item


@transaction.atomic
def submit_feedback(
    *, user: Any = None, source: str, category: str, body: str, severity: str, segment: str = ""
) -> FeedbackCase:
    redacted, _ = redact_public_text(body)
    key = normalize_query(f"{category} {redacted}")[:500]
    duplicate = FeedbackCase.objects.filter(normalized_key=key).exclude(status="closed").first()
    if duplicate:
        FeedbackCase.objects.filter(pk=duplicate.pk).update(frequency=F("frequency") + 1)
    return FeedbackCase.objects.create(
        public_number=human_reference("VOC", uuid.uuid4(), 16),
        user=user,
        source=source,
        category=category,
        normalized_key=key,
        body_encrypted=encrypt_text(body),
        body_redacted=redacted,
        severity=severity,
        segment=segment,
        duplicate_of=duplicate,
        status="duplicate" if duplicate else "submitted",
        review_due_at=timezone.now() + timedelta(days=7 if severity == "normal" else 1),
    )
