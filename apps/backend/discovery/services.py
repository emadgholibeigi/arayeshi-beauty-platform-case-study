from __future__ import annotations

import hashlib
import json
from datetime import timedelta
from typing import Any

from django.conf import settings
from django.db import transaction
from django.db.models import F, Max
from django.utils import timezone

from catalog.models import CatalogProjection, CatalogRevision, Product

from .models import (
    ComparisonItem,
    ComparisonSet,
    ContentEntry,
    ContentRevision,
    SearchEvent,
    SearchGap,
)
from .normalization import fingerprint, normalize_query, redact_query, safe_filters


class DiscoveryWorkflowError(ValueError):
    pass


def session_fingerprint(value: str) -> str:
    return hashlib.sha256(f"{settings.SECRET_KEY}:{value[:200]}".encode()).hexdigest()


@transaction.atomic
def record_search_event(
    *,
    event_type: str,
    consent: bool,
    consent_version: str,
    session_id: str,
    query: str,
    filters: object,
    user: Any | None = None,
    result_count: int = 0,
    result_entity_type: str = "",
    result_entity_id: Any | None = None,
    position: int | None = None,
    latency_ms: int | None = None,
    backend: str = "",
    metadata: object = None,
) -> SearchEvent | None:
    if not consent:
        return None
    if not consent_version.strip():
        raise DiscoveryWorkflowError("A consent version is required for search analytics")
    redacted, contains_sensitive = redact_query(query)
    query_key = fingerprint(redacted, settings.SECRET_KEY) if redacted else ""
    clean_metadata = metadata if isinstance(metadata, dict) else {}
    clean_metadata = {
        str(key)[:80]: value
        for key, value in list(clean_metadata.items())[:20]
        if isinstance(value, (str, int, float, bool))
    }
    event = SearchEvent.objects.create(
        event_type=event_type,
        user=user if getattr(user, "is_authenticated", False) else None,
        session_hash=session_fingerprint(session_id),
        locale="fa-IR",
        query_redacted=redacted,
        query_fingerprint=query_key,
        filters=safe_filters(filters),
        result_count=max(result_count, 0),
        result_entity_type=result_entity_type,
        result_entity_id=result_entity_id,
        position=position,
        latency_ms=latency_ms,
        backend=backend[:24],
        consent_version=consent_version[:40],
        metadata={**clean_metadata, "sensitive_redaction_applied": contains_sensitive},
        retention_expires_at=timezone.now() + timedelta(days=settings.SEARCH_EVENT_RETENTION_DAYS),
    )
    if (
        event_type in (SearchEvent.EventType.ZERO_RESULT, SearchEvent.EventType.SEARCH)
        and result_count == 0
    ):
        upsert_search_gap(redacted=redacted, query_fingerprint=query_key)
    return event


def upsert_search_gap(*, redacted: str, query_fingerprint: str) -> SearchGap | None:
    if not redacted or not query_fingerprint or "[" in redacted:
        return None
    now = timezone.now()
    gap, created = SearchGap.objects.get_or_create(
        locale="fa-IR",
        query_fingerprint=query_fingerprint,
        defaults={
            "normalized_query": normalize_query(redacted),
            "sample_redacted": redacted,
            "due_at": now + timedelta(hours=settings.SEARCH_GAP_SLA_HOURS),
            "last_seen_at": now,
        },
    )
    if not created:
        SearchGap.objects.filter(pk=gap.pk).update(
            occurrences=F("occurrences") + 1, last_seen_at=now, updated_at=now
        )
        gap.refresh_from_db()
    return gap


def comparison_payload(slugs: list[str]) -> dict[str, Any]:
    unique = list(dict.fromkeys(slugs))
    if len(unique) < 2 or len(unique) > 4:
        raise DiscoveryWorkflowError("Comparison requires 2 to 4 unique products")
    projections = list(
        CatalogProjection.objects.filter(
            target=CatalogProjection.Target.PUBLIC,
            entity_type=CatalogRevision.EntityType.PRODUCT,
            status="ready",
            document__slug__in=unique,
        )
    )
    by_slug = {str(item.document.get("slug")): item.document for item in projections}
    if set(by_slug) != set(unique):
        raise DiscoveryWorkflowError("Every compared product must be published")
    products = [by_slug[slug] for slug in unique]
    category_slugs = {item.get("category", {}).get("slug") for item in products}
    if len(category_slugs) != 1:
        raise DiscoveryWorkflowError("Only products in the same leaf category can be compared")
    attribute_codes = sorted(
        {code for product in products for code in product.get("attributes", {})}
    )
    rows: list[dict[str, Any]] = []
    fixed = {
        "lifecycle": [product.get("lifecycle") for product in products],
        "coverage_level": [product.get("coverage_level") for product in products],
        "revision": [product.get("revision") for product in products],
        "source_count": [len(product.get("sources", [])) for product in products],
        "ingredient_count": [
            sum(len(formula.get("ingredients", [])) for formula in product.get("formulas", []))
            for product in products
        ],
    }
    for label, values in fixed.items():
        rows.append(
            {"code": label, "values": values, "different": len({str(v) for v in values}) > 1}
        )
    for code in attribute_codes:
        values = [product.get("attributes", {}).get(code) for product in products]
        rows.append(
            {
                "code": code,
                "values": values,
                "different": len({json.dumps(v, sort_keys=True) for v in values}) > 1,
            }
        )
    return {
        "category": products[0].get("category"),
        "products": products,
        "rows": rows,
        "source_notice": "هر ستون از revision منتشرشده و منابع همان محصول خوانده شده است.",
    }


@transaction.atomic
def save_comparison(*, user: Any, name: str, slugs: list[str], public: bool) -> ComparisonSet:
    payload = comparison_payload(slugs)
    products = list(Product.objects.filter(slug__in=slugs, published_revision__isnull=False))
    product_map = {item.slug: item for item in products}
    comparison, _ = ComparisonSet.objects.update_or_create(
        user=user, name=name, defaults={"public": public}
    )
    ComparisonItem.objects.filter(comparison=comparison).delete()
    for position, product_payload in enumerate(payload["products"], start=1):
        ComparisonItem.objects.create(
            comparison=comparison,
            product=product_map[str(product_payload["slug"])],
            position=position,
        )
    return comparison


def _content_hash(data: dict[str, Any]) -> str:
    canonical = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


@transaction.atomic
def create_content_revision(
    *, entry: ContentEntry, actor: Any, data: dict[str, Any], change_summary: str
) -> ContentRevision:
    latest = entry.revisions.aggregate(number=Max("revision_number"))["number"] or 0
    required = ("title", "excerpt", "body", "seo_title", "seo_description", "canonical_path")
    missing = [field for field in required if not data.get(field)]
    if missing:
        raise DiscoveryWorkflowError(f"Missing content fields: {', '.join(missing)}")
    if not isinstance(data["body"], list) or not data["body"]:
        raise DiscoveryWorkflowError("Content body must contain structured blocks")
    return ContentRevision.objects.create(
        entry=entry,
        revision_number=latest + 1,
        title=str(data["title"]),
        excerpt=str(data["excerpt"]),
        body=data["body"],
        seo_title=str(data["seo_title"]),
        seo_description=str(data["seo_description"]),
        canonical_path=str(data["canonical_path"]),
        schema_type=str(data.get("schema_type", "Article")),
        source_label=str(data.get("source_label", "Arayeshi editorial")),
        source_url=str(data.get("source_url", "")),
        related_entities=data.get("related_entities", []),
        content_hash=_content_hash(data),
        change_summary=change_summary,
        created_by=actor,
        knowledge_eligible=bool(data.get("knowledge_eligible", True)),
    )


@transaction.atomic
def submit_content(revision: ContentRevision, actor: Any) -> ContentRevision:
    if revision.created_by_id != actor.id or revision.state not in (
        ContentRevision.State.DRAFT,
        ContentRevision.State.CHANGES_REQUESTED,
    ):
        raise DiscoveryWorkflowError("Only the author can submit an editable revision")
    revision.state = ContentRevision.State.IN_REVIEW
    revision.submitted_at = timezone.now()
    revision.save(update_fields=("state", "submitted_at", "updated_at"))
    return revision


@transaction.atomic
def review_content(
    revision: ContentRevision, reviewer: Any, approve: bool, note: str
) -> ContentRevision:
    if revision.state != ContentRevision.State.IN_REVIEW:
        raise DiscoveryWorkflowError("Content is not awaiting review")
    if revision.created_by_id == reviewer.id:
        raise DiscoveryWorkflowError("The author cannot review their own content")
    revision.reviewed_by = reviewer
    revision.reviewed_at = timezone.now()
    revision.review_note = note
    revision.state = (
        ContentRevision.State.APPROVED if approve else ContentRevision.State.CHANGES_REQUESTED
    )
    revision.save(
        update_fields=("reviewed_by", "reviewed_at", "review_note", "state", "updated_at")
    )
    return revision


@transaction.atomic
def publish_content(revision: ContentRevision, publisher: Any) -> ContentRevision:
    if revision.state != ContentRevision.State.APPROVED:
        raise DiscoveryWorkflowError("Only approved content can be published")
    if publisher.id in (revision.created_by_id, revision.reviewed_by_id):
        raise DiscoveryWorkflowError("Publisher must be independent from author and reviewer")
    entry = ContentEntry.objects.select_for_update().get(pk=revision.entry_id)
    if entry.published_revision_id:
        ContentRevision.objects.filter(pk=entry.published_revision_id).update(
            state=ContentRevision.State.SUPERSEDED
        )
    revision.state = ContentRevision.State.PUBLISHED
    revision.published_by = publisher
    revision.published_at = timezone.now()
    revision.save(update_fields=("state", "published_by", "published_at", "updated_at"))
    entry.published_revision = revision
    entry.status = "published"
    entry.save(update_fields=("published_revision", "status", "updated_at"))
    return revision
