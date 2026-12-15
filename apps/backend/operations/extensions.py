from __future__ import annotations

import hashlib
import uuid
from collections import Counter
from datetime import timedelta
from typing import Any

from django.db import transaction
from django.db.models import Count, F, Q
from django.utils import timezone

from catalog.models import SKU, Product
from marketplace.models import Offer, StockItem
from operations.models import (
    AIProviderProfile,
    AIResearchJob,
    BehaviorEvent,
    ProductNarrationRequest,
    RecommendationImpression,
    RecommendationSnapshot,
    Subscription,
    SubscriptionPlan,
)


class ExtensionError(ValueError):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        super().__init__(message)


def _reference(prefix: str) -> str:
    return f"{prefix}-{uuid.uuid4().hex[:16].upper()}"


@transaction.atomic
def record_behavior(
    *,
    event: str,
    surface: str,
    consent_scope: str,
    idempotency_key: str,
    occurred_at: Any,
    user: Any = None,
    session_token: str = "",
    sku_id: uuid.UUID | None = None,
    query: str = "",
    context: dict[str, Any] | None = None,
) -> BehaviorEvent:
    if event not in BehaviorEvent.Event.values:
        raise ExtensionError("behavior_event", "Unsupported behavior event")
    if consent_scope != "personalization":
        raise ExtensionError("personalization_consent", "Personalization consent is required")
    existing = BehaviorEvent.objects.filter(idempotency_key=idempotency_key).first()
    if existing:
        return existing
    sku = SKU.objects.filter(pk=sku_id).first() if sku_id else None
    session_hash = (
        hashlib.sha256(session_token.encode()).hexdigest() if session_token else ""
    )
    return BehaviorEvent.objects.create(
        user=user if getattr(user, "is_authenticated", False) else None,
        session_hash=session_hash,
        event=event,
        sku=sku,
        query_redacted=query[:300],
        surface=surface,
        context=context or {},
        consent_scope=consent_scope,
        idempotency_key=idempotency_key,
        occurred_at=occurred_at,
    )


def _eligible_skus() -> list[SKU]:
    offer_skus = Offer.objects.filter(status="active").values_list("sku_id", flat=True)
    stocked = (
        StockItem.objects.annotate(
            available_quantity=F("on_hand") - F("reserved") - F("damaged")
        )
        .filter(available_quantity__gt=0)
        .values_list("sku_id", flat=True)
    )
    return list(
        SKU.objects.filter(
            id__in=offer_skus,
            lifecycle="active",
            product__lifecycle="active",
            product__published_revision__isnull=False,
        )
        .filter(id__in=stocked)
        .select_related("product__brand", "product__category")[:500]
    )


@transaction.atomic
def recommendation_feed(
    *,
    user: Any = None,
    session_token: str = "",
    personalization_enabled: bool = False,
    limit: int = 20,
) -> dict[str, Any]:
    candidates = _eligible_skus()
    user_id = getattr(user, "id", None) if getattr(user, "is_authenticated", False) else None
    session_hash = hashlib.sha256(session_token.encode()).hexdigest() if session_token else ""
    category_weights: Counter[str] = Counter()
    brand_weights: Counter[str] = Counter()
    negative_skus: set[str] = set()
    if personalization_enabled and (user_id or session_hash):
        events = BehaviorEvent.objects.filter(consent_scope="personalization")
        events = events.filter(Q(user_id=user_id) | Q(session_hash=session_hash))
        events = events.select_related("sku__product")[:1000]
        weight = {
            "view": 1,
            "click": 2,
            "wishlist": 4,
            "cart_add": 5,
            "purchase": 8,
            "rating": 5,
            "return": -8,
            "hide": -20,
            "not_interested": -20,
        }
        for item in events:
            if item.sku_id is None:
                continue
            value = weight.get(item.event, 0)
            if value < 0:
                negative_skus.add(str(item.sku_id))
            category_weights[str(item.sku.product.category_id)] += value
            brand_weights[str(item.sku.product.brand_id)] += value
    popularity = dict(
        BehaviorEvent.objects.filter(event__in=("view", "click", "cart_add", "purchase"))
        .exclude(sku_id=None)
        .values("sku_id")
        .annotate(score=Count("id"))
        .values_list("sku_id", "score")
    )
    ranked: list[tuple[int, SKU, list[str]]] = []
    for sku in candidates:
        if str(sku.id) in negative_skus:
            continue
        reasons: list[str] = []
        score = int(popularity.get(sku.id, 0))
        category_score = category_weights[str(sku.product.category_id)]
        brand_score = brand_weights[str(sku.product.brand_id)]
        if category_score > 0:
            score += category_score * 5
            reasons.append("category_affinity")
        if brand_score > 0:
            score += brand_score * 4
            reasons.append("brand_affinity")
        if popularity.get(sku.id):
            reasons.append("popular_now")
        if not reasons:
            reasons.append("available_selection")
        ranked.append((score, sku, reasons))
    ranked.sort(key=lambda row: (-row[0], row[1].product.canonical_name, row[1].name))
    selected = ranked[: max(1, min(limit, 50))]
    snapshot = RecommendationSnapshot.objects.create(
        user_id=user_id,
        session_hash=session_hash,
        model_version="hybrid-eligibility-v1",
        candidates=[str(row[1].id) for row in selected],
        eligibility={"in_stock": True, "active_catalog": True},
        personalized=bool(personalization_enabled and (category_weights or brand_weights)),
        expires_at=timezone.now() + timedelta(hours=4),
    )
    results = []
    for rank, (_, sku, reasons) in enumerate(selected, start=1):
        RecommendationImpression.objects.create(
            snapshot=snapshot, sku=sku, rank=rank, reason_codes=reasons
        )
        results.append(
            {
                "sku_id": str(sku.id),
                "product_slug": sku.product.slug,
                "product_name": sku.product.canonical_name,
                "sku_name": sku.name,
                "brand": sku.product.brand.canonical_name,
                "reason_codes": reasons,
                "explanation": _reason_text(reasons),
                "rank": rank,
                "sponsored": False,
            }
        )
    return {
        "snapshot_id": str(snapshot.id),
        "personalized": snapshot.personalized,
        "results": results,
    }


def _reason_text(reasons: list[str]) -> str:
    labels = {
        "category_affinity": "با دسته‌های مورد علاقه شما هماهنگ است",
        "brand_affinity": "به برندهایی که بررسی کرده‌اید نزدیک است",
        "popular_now": "در میان کاربران محبوب است",
        "available_selection": "انتخاب موجود و قابل خرید",
    }
    return "؛ ".join(labels[item] for item in reasons if item in labels)


@transaction.atomic
def subscribe(*, user: Any, plan_id: uuid.UUID) -> Subscription:
    plan = SubscriptionPlan.objects.filter(pk=plan_id, enabled=True).first()
    if plan is None:
        raise ExtensionError("subscription_plan", "Subscription plan is unavailable")
    active = Subscription.objects.filter(
        user=user, status__in=(Subscription.Status.PENDING, Subscription.Status.ACTIVE)
    ).first()
    if active:
        raise ExtensionError("subscription_exists", "User already has an active subscription")
    return Subscription.objects.create(
        user=user,
        plan=plan,
        plan_snapshot={
            "code": plan.code,
            "name": plan.name,
            "version": plan.version,
            "price_minor": plan.price_minor,
            "currency": plan.currency,
            "benefits": plan.benefits,
        },
    )


@transaction.atomic
def create_research_job(
    *, requested_by: Any, question: str, allowed_domains: list[str], product_id: uuid.UUID | None
) -> AIResearchJob:
    product = Product.objects.filter(pk=product_id).first() if product_id else None
    domains = sorted({item.strip().lower() for item in allowed_domains if item.strip()})
    if not domains:
        raise ExtensionError("research_domains", "At least one approved domain is required")
    return AIResearchJob.objects.create(
        public_number=_reference("AIR"),
        product=product,
        requested_by=requested_by,
        question=question,
        allowed_domains=domains,
    )


@transaction.atomic
def create_narration_request(
    *,
    requested_by: Any,
    product_id: uuid.UUID,
    product_revision_id: uuid.UUID,
    locale: str,
    voice: str,
    tone: str,
    target_duration_seconds: int,
) -> ProductNarrationRequest:
    product = Product.objects.filter(
        pk=product_id, published_revision_id=product_revision_id
    ).first()
    if product is None:
        raise ExtensionError("product_revision", "Published product revision does not match")
    return ProductNarrationRequest.objects.create(
        public_number=_reference("AUD"),
        product=product,
        product_revision_id=product_revision_id,
        requested_by=requested_by,
        locale=locale,
        voice=voice,
        tone=tone,
        target_duration_seconds=target_duration_seconds,
        source_citations=[
            {
                "source_type": "catalog_product",
                "source_id": str(product.id),
                "revision": str(product.published_revision.revision_number),
                "url": f"/products/{product.slug}",
            }
        ],
    )


def provider_health_projection() -> list[dict[str, Any]]:
    return list(
        AIProviderProfile.objects.order_by("priority", "code").values(
            "id",
            "code",
            "kind",
            "display_name",
            "base_url",
            "credential_reference",
            "enabled",
            "priority",
            "data_classification_limit",
            "health",
            "last_health_check_at",
            "settings",
        )
    )
