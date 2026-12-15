from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections.abc import Iterable
from decimal import Decimal
from typing import Any

from django.core.serializers.json import DjangoJSONEncoder
from django.db import transaction
from django.db.models import Q
from django.utils import timezone

from core.services import audit, enqueue_event

from .models import (
    SKU,
    AttributeDefinition,
    Brand,
    CatalogMerge,
    CatalogName,
    CatalogProjection,
    CatalogRevision,
    Category,
    CategoryClosure,
    ConnectorDefinition,
    DuplicateCandidate,
    EntityCandidate,
    ImportBatch,
    ImportRow,
    MediaAsset,
    Product,
    ProductAttributeValue,
    RecallNotice,
    RevisionEvidence,
    Source,
)


class CatalogWorkflowError(ValueError):
    def __init__(self, message: str, *, issues: list[dict[str, str]] | None = None) -> None:
        super().__init__(message)
        self.issues = issues or []


def canonical_json(value: Any) -> str:
    return json.dumps(
        value,
        cls=DjangoJSONEncoder,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    )


def content_hash(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode()).hexdigest()


def localized_name(value: Any, fallback: str) -> str:
    """Keep the public catalog contract scalar while revision data stays multilingual."""
    if isinstance(value, dict):
        return str(value.get("fa") or value.get("en") or fallback)
    return str(value or fallback)


def normalize_name(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).casefold().strip()
    for source, target in (("ي", "ی"), ("ك", "ک"), ("ۀ", "ه"), ("ة", "ه")):
        value = value.replace(source, target)
    value = "".join(char for char in value if not unicodedata.combining(char))
    return re.sub(r"[^\w]+", " ", value, flags=re.UNICODE).strip()


@transaction.atomic
def rebuild_category_closure() -> None:
    categories = list(Category.objects.select_related("parent").order_by("id"))
    by_id = {category.id: category for category in categories}
    CategoryClosure.objects.all().delete()
    rows: list[CategoryClosure] = []
    for category in categories:
        seen: set[Any] = set()
        current: Category | None = category
        depth = 0
        ancestors: list[Category] = []
        while current is not None:
            if current.id in seen:
                raise CatalogWorkflowError(f"Taxonomy cycle detected at {category.code}")
            seen.add(current.id)
            ancestors.append(current)
            rows.append(CategoryClosure(ancestor=current, descendant=category, depth=depth))
            current = by_id.get(current.parent_id) if current.parent_id else None
            depth += 1
        path = "/".join(item.slug for item in reversed(ancestors))
        Category.objects.filter(pk=category.pk).update(path=path, depth=len(ancestors) - 1)
    CategoryClosure.objects.bulk_create(rows)


CatalogEntity = Brand | Product | SKU


def entity_for_revision(revision: CatalogRevision, *, lock: bool = False) -> CatalogEntity:
    if revision.entity_type == CatalogRevision.EntityType.BRAND:
        brand_query = Brand.objects.select_for_update() if lock else Brand.objects
        entity: CatalogEntity | None = brand_query.filter(pk=revision.entity_id).first()
    elif revision.entity_type == CatalogRevision.EntityType.PRODUCT:
        product_query = Product.objects.select_for_update() if lock else Product.objects
        entity = product_query.filter(pk=revision.entity_id).first()
    elif revision.entity_type == CatalogRevision.EntityType.SKU:
        sku_query = SKU.objects.select_for_update() if lock else SKU.objects
        entity = sku_query.filter(pk=revision.entity_id).first()
    else:
        raise CatalogWorkflowError("Unsupported catalog entity type")
    if entity is None:
        raise CatalogWorkflowError("Catalog entity no longer exists")
    return entity


@transaction.atomic
def create_revision(
    *,
    entity: CatalogEntity,
    entity_type: str,
    data: dict[str, Any],
    actor: Any,
    change_summary: str,
) -> CatalogRevision:
    latest = (
        CatalogRevision.objects.filter(entity_type=entity_type, entity_id=entity.pk)
        .order_by("-revision_number")
        .first()
    )
    revision = CatalogRevision.objects.create(
        entity_type=entity_type,
        entity_id=entity.pk,
        revision_number=(latest.revision_number + 1) if latest else 1,
        based_on=latest,
        data=data,
        change_summary=change_summary,
        content_hash=content_hash(data),
        created_by=actor,
    )
    audit(
        actor=actor,
        action="catalog.revision.created",
        resource_type=entity_type,
        resource_id=str(entity.pk),
        metadata={"revision": revision.revision_number},
    )
    return revision


def required_attribute_codes(product: Product) -> set[str]:
    category_ids = CategoryClosure.objects.filter(descendant=product.category).values_list(
        "ancestor_id", flat=True
    )
    return set(
        AttributeDefinition.objects.filter(
            category_id__in=category_ids, required_for_publish=True
        ).values_list("code", flat=True)
    )


def revision_validation_issues(revision: CatalogRevision) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []
    entity = entity_for_revision(revision)
    evidence = RevisionEvidence.objects.filter(revision=revision).select_related("source")
    if not evidence.exists():
        issues.append({"code": "source_required", "field": "evidence", "message": "منبع لازم است"})
    for item in evidence:
        if item.source.status != Source.Status.ACTIVE:
            issues.append(
                {"code": "source_inactive", "field": "evidence", "message": item.source.name}
            )
        if not item.license_confirmed or not item.source.redistribution_allowed:
            issues.append(
                {"code": "license_unconfirmed", "field": "evidence", "message": item.source.name}
            )
        if item.valid_until and item.valid_until <= timezone.now():
            issues.append(
                {"code": "source_expired", "field": "evidence", "message": item.source.name}
            )
    data = revision.data
    required: dict[str, tuple[str, ...]] = {
        CatalogRevision.EntityType.BRAND: ("name", "description"),
        CatalogRevision.EntityType.PRODUCT: (
            "name",
            "description",
            "usage",
            "warnings",
            "attributes",
        ),
        CatalogRevision.EntityType.SKU: ("name", "code"),
    }
    for field in required[revision.entity_type]:
        if data.get(field) in (None, "", [], {}):
            issues.append(
                {"code": "required_field", "field": field, "message": f"{field} is required"}
            )
    if isinstance(entity, Product):
        supplied = set((data.get("attributes") or {}).keys())
        supplied.update(
            ProductAttributeValue.objects.filter(product=entity).values_list(
                "definition__code", flat=True
            )
        )
        for code in sorted(required_attribute_codes(entity) - supplied):
            issues.append(
                {
                    "code": "required_attribute",
                    "field": f"attributes.{code}",
                    "message": f"Attribute {code} is required",
                }
            )
    assets = MediaAsset.objects.filter(
        entity_type=revision.entity_type, entity_id=revision.entity_id
    )
    for asset in assets:
        if asset.status != MediaAsset.Status.APPROVED or not asset.rights_verified_at:
            issues.append(
                {
                    "code": "media_rights",
                    "field": "media",
                    "message": f"Rights not verified for asset {asset.id}",
                }
            )
        if asset.rights_expires_at and asset.rights_expires_at <= timezone.now():
            issues.append({"code": "media_expired", "field": "media", "message": str(asset.id)})
    machine_sensitive = CatalogName.objects.filter(
        entity_type=revision.entity_type,
        entity_id=revision.entity_id,
        machine_generated=True,
        status__in=("draft", "machine_draft"),
    ).exists()
    if machine_sensitive:
        issues.append(
            {
                "code": "translation_review_required",
                "field": "translations",
                "message": "Machine translations require human review",
            }
        )
    return issues


def completeness_score(revision: CatalogRevision) -> Decimal:
    base_fields_by_type: dict[str, list[str]] = {
        CatalogRevision.EntityType.BRAND: ["name", "description"],
        CatalogRevision.EntityType.PRODUCT: [
            "name",
            "description",
            "usage",
            "warnings",
            "attributes",
        ],
        CatalogRevision.EntityType.SKU: ["name", "code"],
    }
    base_fields = base_fields_by_type[revision.entity_type]
    evidence_point = 1 if revision.evidence.exists() else 0
    filled = sum(1 for field in base_fields if revision.data.get(field) not in (None, "", [], {}))
    return Decimal(str(round((filled + evidence_point) * 100 / (len(base_fields) + 1), 2)))


@transaction.atomic
def submit_revision(*, revision: CatalogRevision, actor: Any) -> CatalogRevision:
    revision = CatalogRevision.objects.select_for_update().get(pk=revision.pk)
    if revision.created_by_id != actor.id:
        raise CatalogWorkflowError("Only the author can submit this revision")
    if revision.state not in (
        CatalogRevision.State.DRAFT,
        CatalogRevision.State.CHANGES_REQUESTED,
    ):
        raise CatalogWorkflowError("Revision cannot be submitted from its current state")
    issues = revision_validation_issues(revision)
    revision.validation_report = {"issues": issues, "checked_at": timezone.now().isoformat()}
    revision.completeness_score = completeness_score(revision)
    revision.state = CatalogRevision.State.IN_REVIEW
    revision.submitted_at = timezone.now()
    revision.lock_version += 1
    revision.save(
        update_fields=(
            "validation_report",
            "completeness_score",
            "state",
            "submitted_at",
            "lock_version",
            "updated_at",
        )
    )
    return revision


@transaction.atomic
def review_revision(
    *, revision: CatalogRevision, reviewer: Any, approve: bool, note: str
) -> CatalogRevision:
    revision = CatalogRevision.objects.select_for_update().get(pk=revision.pk)
    if revision.state != CatalogRevision.State.IN_REVIEW:
        raise CatalogWorkflowError("Only an in-review revision can be reviewed")
    if revision.created_by_id == reviewer.id:
        raise CatalogWorkflowError("Two-person control: author cannot review their own revision")
    issues = revision_validation_issues(revision)
    if approve and issues:
        raise CatalogWorkflowError("Revision has blocking validation issues", issues=issues)
    revision.state = (
        CatalogRevision.State.APPROVED if approve else CatalogRevision.State.CHANGES_REQUESTED
    )
    revision.reviewed_by = reviewer
    revision.reviewed_at = timezone.now()
    revision.review_note = note
    revision.validation_report = {"issues": issues, "checked_at": timezone.now().isoformat()}
    revision.completeness_score = completeness_score(revision)
    revision.lock_version += 1
    revision.save()
    audit(
        actor=reviewer,
        action="catalog.revision.reviewed",
        resource_type=revision.entity_type,
        resource_id=str(revision.entity_id),
        reason=note,
        metadata={"decision": revision.state, "revision": revision.revision_number},
    )
    return revision


def product_public_document(product: Product, revision: CatalogRevision) -> dict[str, Any]:
    claims = [
        {
            "kind": item.kind,
            "text": item.text,
            "locale": item.locale,
            "market": item.market,
            "source": item.source.name,
            "source_url": item.source_url,
            "observed_at": item.observed_at.isoformat(),
        }
        for item in product.claims.filter(status="verified").select_related("source")
    ]
    formulas: list[dict[str, Any]] = []
    for formula in product.formulas.filter(status="current").select_related("source"):
        formulas.append(
            {
                "id": str(formula.id),
                "market": formula.market,
                "version": formula.version_label,
                "packaging_check_required": formula.packaging_check_required,
                "source": formula.source.name,
                "source_url": formula.source_url,
                "ingredients": [
                    {
                        "inci": item.ingredient.inci_name,
                        "name_fa": item.ingredient.common_name_fa,
                        "functions": item.ingredient.functions,
                        "position": item.position,
                        "may_contain": item.may_contain,
                    }
                    for item in formula.items.select_related("ingredient")
                ],
            }
        )
    media = [
        {
            "id": str(item.id),
            "kind": item.kind,
            "url": item.storage_key or item.original_url,
            "alt": item.alt_fa or item.alt_en,
            "aspect_ratio": item.aspect_ratio,
            "dominant_color": item.dominant_color,
            "attribution": item.attribution,
            "license_code": item.license_code,
            "license_url": item.license_url,
        }
        for item in MediaAsset.objects.filter(
            entity_type=CatalogRevision.EntityType.PRODUCT,
            entity_id=product.id,
            status=MediaAsset.Status.APPROVED,
        ).order_by("position")
    ]
    sources = [
        {
            "name": item.source.name,
            "publisher": item.publisher,
            "url": item.source_url,
            "market": item.market,
            "locale": item.locale,
            "observed_at": item.observed_at.isoformat(),
            "snapshot_sha256": item.snapshot.checksum_sha256 if item.snapshot else "",
            "license_code": item.source.license_code,
            "license_url": item.source.license_url,
            "attribution_required": item.source.attribution_required,
        }
        for item in revision.evidence.select_related("source", "snapshot")
    ]
    active_recalls = [
        {
            "reference": recall.reference,
            "title": recall.title,
            "severity": recall.severity,
            "consumer_action": recall.consumer_action,
            "source_url": recall.source_url,
        }
        for recall in product.recalls.filter(status=RecallNotice.Status.ACTIVE)
    ]
    return {
        "id": str(product.id),
        "slug": product.slug,
        "name": localized_name(revision.data.get("name"), product.canonical_name),
        "brand": {
            "name": product.brand.canonical_name,
            "name_fa": product.brand.name_fa,
            "slug": product.brand.slug,
        },
        "category": {
            "name": product.category.name_fa,
            "slug": product.category.slug,
            "path": product.category.path,
        },
        "lifecycle": product.lifecycle,
        "coverage_level": product.coverage_level,
        "revision": revision.revision_number,
        "published_at": revision.published_at.isoformat() if revision.published_at else None,
        "description": revision.data.get("description", {}),
        "usage": revision.data.get("usage", {}),
        "warnings": revision.data.get("warnings", {}),
        "attributes": revision.data.get("attributes", {}),
        "ingredient_text": revision.data.get("ingredient_text", ""),
        "claims": claims,
        "formulas": formulas,
        "media": media,
        "sources": sources,
        "skus": [sku_public_document(item) for item in product.skus.all()],
        "recalls": active_recalls,
        "availability": "recalled" if active_recalls else "catalog_only",
        "formula_notice": "ترکیبات ممکن است با بازار و زمان تغییر کند؛ بسته‌بندی را بررسی کنید.",
    }


def brand_public_document(brand: Brand, revision: CatalogRevision) -> dict[str, Any]:
    return {
        "id": str(brand.id),
        "slug": brand.slug,
        "name": localized_name(revision.data.get("name"), brand.canonical_name),
        "name_fa": brand.name_fa,
        "country_code": brand.country_code,
        "official_website": brand.official_website,
        "description": revision.data.get("description", {}),
        "coverage_level": brand.coverage_level,
        "revision": revision.revision_number,
        "products_count": brand.products.filter(published_revision__isnull=False).count(),
        "sources": [
            {
                "name": item.source.name,
                "url": item.source_url,
                "observed_at": item.observed_at.isoformat(),
                "license_code": item.source.license_code,
                "license_url": item.source.license_url,
                "attribution_required": item.source.attribution_required,
            }
            for item in revision.evidence.select_related("source")
        ],
    }


def sku_public_document(sku: SKU) -> dict[str, Any]:
    revision = sku.published_revision
    data = revision.data if revision else {}
    return {
        "id": str(sku.id),
        "code": sku.code,
        "name": localized_name(data.get("name"), sku.name),
        "gtin": sku.gtin,
        "mpn": sku.mpn,
        "shade_code": sku.shade_code,
        "shade_name": sku.shade_name,
        "quantity": {
            "value": str(sku.quantity_value) if sku.quantity_value is not None else None,
            "unit": sku.quantity_unit,
        },
        "market": sku.market,
        "lifecycle": sku.lifecycle,
        "published": revision is not None,
    }


def projection_document(entity: CatalogEntity, revision: CatalogRevision) -> dict[str, Any]:
    if isinstance(entity, Product):
        return product_public_document(entity, revision)
    if isinstance(entity, Brand):
        return brand_public_document(entity, revision)
    if isinstance(entity, SKU):
        return sku_public_document(entity)
    raise CatalogWorkflowError("Unsupported projection entity")


@transaction.atomic
def publish_revision(*, revision: CatalogRevision, publisher: Any) -> CatalogRevision:
    revision = CatalogRevision.objects.select_for_update().get(pk=revision.pk)
    entity = entity_for_revision(revision, lock=True)
    if revision.state not in (CatalogRevision.State.APPROVED, CatalogRevision.State.SCHEDULED):
        raise CatalogWorkflowError("Only an approved revision can be published")
    if revision.created_by_id == publisher.id or revision.reviewed_by_id == publisher.id:
        raise CatalogWorkflowError("Publisher must be independent from author and reviewer")
    issues = revision_validation_issues(revision)
    if issues:
        raise CatalogWorkflowError("Revision has blocking validation issues", issues=issues)
    previous = getattr(entity, "published_revision", None)
    if previous and previous.pk != revision.pk:
        CatalogRevision.objects.filter(pk=previous.pk).update(
            state=CatalogRevision.State.SUPERSEDED
        )
    now = timezone.now()
    revision.state = CatalogRevision.State.PUBLISHED
    revision.published_by = publisher
    revision.published_at = now
    revision.validation_report = {"issues": [], "checked_at": now.isoformat()}
    revision.completeness_score = completeness_score(revision)
    revision.save()
    entity.published_revision = revision
    if isinstance(entity, Brand):
        entity.status = Brand.Status.ACTIVE
        entity.coverage_level = max(entity.coverage_level, "D3")
        entity.save(update_fields=("published_revision", "status", "coverage_level", "updated_at"))
    elif isinstance(entity, Product):
        entity.coverage_level = max(entity.coverage_level, "D3")
        entity.save(update_fields=("published_revision", "coverage_level", "updated_at"))
    else:
        entity.save(update_fields=("published_revision", "updated_at"))
    document = projection_document(entity, revision)
    digest = content_hash(document)
    for target in CatalogProjection.Target.values:
        CatalogProjection.objects.update_or_create(
            entity_type=revision.entity_type,
            entity_id=revision.entity_id,
            target=target,
            defaults={"revision": revision, "document": document, "document_hash": digest},
        )
    enqueue_event(
        event_type="catalog.entity.published",
        aggregate_type=revision.entity_type,
        aggregate_id=str(revision.entity_id),
        deduplication_key=f"catalog-publish:{revision.id}:{revision.content_hash}",
        payload={"revision_id": str(revision.id), "projection_hash": digest},
    )
    audit(
        actor=publisher,
        action="catalog.revision.published",
        resource_type=revision.entity_type,
        resource_id=str(revision.entity_id),
        metadata={
            "revision": revision.revision_number,
            "previous": str(previous.pk) if previous else "",
        },
    )
    return revision


@transaction.atomic
def rollback_publication(
    *, entity_type: str, entity_id: Any, actor: Any, reason: str
) -> CatalogRevision:
    revision = (
        CatalogRevision.objects.select_for_update()
        .filter(
            entity_type=entity_type,
            entity_id=entity_id,
            state=CatalogRevision.State.SUPERSEDED,
        )
        .order_by("-revision_number")
        .first()
    )
    if revision is None:
        raise CatalogWorkflowError("No safe previous revision exists")
    current = CatalogRevision.objects.filter(
        entity_type=entity_type, entity_id=entity_id, state=CatalogRevision.State.PUBLISHED
    ).first()
    entity = entity_for_revision(revision, lock=True)
    if current:
        current.state = CatalogRevision.State.SUSPENDED
        current.save(update_fields=("state", "updated_at"))
    revision.state = CatalogRevision.State.PUBLISHED
    revision.save(update_fields=("state", "updated_at"))
    entity.published_revision = revision
    entity.save(update_fields=("published_revision", "updated_at"))
    document = projection_document(entity, revision)
    digest = content_hash(document)
    for target in CatalogProjection.Target.values:
        CatalogProjection.objects.update_or_create(
            entity_type=entity_type,
            entity_id=entity_id,
            target=target,
            defaults={"revision": revision, "document": document, "document_hash": digest},
        )
    enqueue_event(
        event_type="catalog.entity.rolled_back",
        aggregate_type=entity_type,
        aggregate_id=str(entity_id),
        deduplication_key=f"catalog-rollback:{current.id if current else 'none'}:{revision.id}",
        payload={"revision_id": str(revision.id), "reason": reason},
    )
    audit(
        actor=actor,
        action="catalog.revision.rolled_back",
        resource_type=entity_type,
        resource_id=str(entity_id),
        reason=reason,
    )
    return revision


@transaction.atomic
def activate_recall(*, recall: RecallNotice, actor: Any) -> RecallNotice:
    recall = RecallNotice.objects.select_for_update().get(pk=recall.pk)
    if recall.status == RecallNotice.Status.ACTIVE:
        return recall
    recall.status = RecallNotice.Status.ACTIVE
    recall.activated_by = actor
    recall.save(update_fields=("status", "activated_by", "updated_at"))
    product_ids = set(recall.products.values_list("id", flat=True))
    product_ids.update(recall.skus.values_list("product_id", flat=True))
    Product.objects.filter(id__in=product_ids).update(lifecycle=Product.Lifecycle.RECALLED)
    for projection in CatalogProjection.objects.filter(
        entity_type=CatalogRevision.EntityType.PRODUCT, entity_id__in=product_ids
    ):
        projection.document["recalls"] = [
            {
                "reference": recall.reference,
                "title": recall.title,
                "severity": recall.severity,
                "consumer_action": recall.consumer_action,
                "source_url": recall.source_url,
            }
        ]
        projection.document["availability"] = "recalled"
        projection.document["lifecycle"] = Product.Lifecycle.RECALLED
        projection.document_hash = content_hash(projection.document)
        projection.save(update_fields=("document", "document_hash", "updated_at"))
    enqueue_event(
        event_type="catalog.recall.activated",
        aggregate_type="recall",
        aggregate_id=str(recall.id),
        deduplication_key=f"catalog-recall:{recall.id}:activated",
        payload={
            "reference": recall.reference,
            "product_ids": [str(item) for item in product_ids],
            "stop_offers": True,
            "notify_affected_buyers": True,
        },
    )
    audit(
        actor=actor,
        action="catalog.recall.activated",
        resource_type="recall",
        resource_id=str(recall.id),
        reason=recall.reference,
    )
    return recall


@transaction.atomic
def merge_duplicate(*, duplicate: DuplicateCandidate, actor: Any, reason: str) -> CatalogMerge:
    duplicate = DuplicateCandidate.objects.select_for_update().get(pk=duplicate.pk)
    if duplicate.status != "pending":
        raise CatalogWorkflowError("Duplicate decision has already been resolved")
    if duplicate.entity_type == CatalogRevision.EntityType.BRAND:
        brand_source = Brand.objects.select_for_update().get(pk=duplicate.source_entity_id)
        brand_target = Brand.objects.select_for_update().get(pk=duplicate.target_entity_id)
        before = {
            "source": brand_source.slug,
            "target": brand_target.slug,
            "product_count": brand_source.products.count(),
        }
        moved: dict[str, int] = {
            "products": brand_source.products.update(brand=brand_target),
            "aliases": 0,
        }
        moved["aliases"] = CatalogName.objects.filter(
            entity_type="brand", entity_id=brand_source.id
        ).update(entity_id=brand_target.id)
        brand_source.status = Brand.Status.MERGED
        brand_source.merged_into = brand_target
        brand_source.save(update_fields=("status", "merged_into", "updated_at"))
    elif duplicate.entity_type == CatalogRevision.EntityType.PRODUCT:
        product_source = Product.objects.select_for_update().get(pk=duplicate.source_entity_id)
        product_target = Product.objects.select_for_update().get(pk=duplicate.target_entity_id)
        conflicting_codes = set(product_source.skus.values_list("code", flat=True)) & set(
            product_target.skus.values_list("code", flat=True)
        )
        if conflicting_codes:
            raise CatalogWorkflowError("SKU code conflict must be resolved before product merge")
        before = {
            "source": product_source.slug,
            "target": product_target.slug,
            "sku_count": product_source.skus.count(),
        }
        moved = {
            "skus": product_source.skus.update(product=product_target),
            "aliases": 0,
        }
        moved["aliases"] = CatalogName.objects.filter(
            entity_type="product", entity_id=product_source.id
        ).update(entity_id=product_target.id)
        product_source.merged_into = product_target
        product_source.lifecycle = Product.Lifecycle.RENAMED
        product_source.published_revision = None
        product_source.save(
            update_fields=("merged_into", "lifecycle", "published_revision", "updated_at")
        )
    else:
        raise CatalogWorkflowError("SKU merge is deferred to identifier conflict review")
    merge = CatalogMerge.objects.create(
        entity_type=duplicate.entity_type,
        source_entity_id=duplicate.source_entity_id,
        target_entity_id=duplicate.target_entity_id,
        before_snapshot=before,
        moved_relations=moved,
        reason=reason,
        merged_by=actor,
    )
    duplicate.status = "merged"
    duplicate.reviewed_by = actor
    duplicate.reviewed_at = timezone.now()
    duplicate.save(update_fields=("status", "reviewed_by", "reviewed_at", "updated_at"))
    audit(
        actor=actor,
        action="catalog.duplicate.merged",
        resource_type=duplicate.entity_type,
        resource_id=str(duplicate.source_entity_id),
        reason=reason,
        metadata={"target": str(duplicate.target_entity_id)},
    )
    return merge


def validate_import_row(row: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, str]]]:
    issues: list[dict[str, str]] = []
    entity_type = str(row.get("entity_type", "")).strip().lower()
    external_id = str(row.get("external_id", "")).strip()
    name = str(row.get("name", "")).strip()
    if entity_type not in CatalogRevision.EntityType.values:
        issues.append({"code": "entity_type", "message": "entity_type is invalid"})
    if not external_id:
        issues.append({"code": "external_id", "message": "external_id is required"})
    if not name:
        issues.append({"code": "name", "message": "name is required"})
    normalized = dict(row)
    normalized["entity_type"] = entity_type
    normalized["external_id"] = external_id
    normalized["name"] = name
    normalized["normalized_name"] = normalize_name(name)
    return normalized, issues


@transaction.atomic
def stage_import(
    *, connector: ConnectorDefinition, rows: Iterable[dict[str, Any]], actor: Any, filename: str
) -> ImportBatch:
    row_list = list(rows)
    digest = content_hash(row_list)
    batch = ImportBatch.objects.create(
        connector=connector,
        mode=ImportBatch.Mode.DRY_RUN,
        status=ImportBatch.Status.VALIDATING,
        filename=filename,
        checksum_sha256=digest,
        total_rows=len(row_list),
        initiated_by=actor,
    )
    valid = warnings = errors = 0
    staged: list[ImportRow] = []
    for number, raw in enumerate(row_list, start=1):
        normalized, issues = validate_import_row(raw)
        status = ImportRow.Status.ERROR if issues else ImportRow.Status.VALID
        errors += int(bool(issues))
        valid += int(not issues)
        staged.append(
            ImportRow(
                batch=batch,
                row_number=number,
                external_id=normalized.get("external_id", ""),
                entity_type=normalized.get("entity_type", ""),
                raw_data=raw,
                normalized_data=normalized,
                status=status,
                issues=issues,
            )
        )
    ImportRow.objects.bulk_create(staged)
    batch.valid_rows = valid
    batch.warning_rows = warnings
    batch.error_rows = errors
    batch.status = ImportBatch.Status.READY if not errors else ImportBatch.Status.FAILED
    batch.save(update_fields=("valid_rows", "warning_rows", "error_rows", "status", "updated_at"))
    audit(
        actor=actor,
        action="catalog.import.staged",
        resource_type="import_batch",
        resource_id=str(batch.id),
        metadata={"rows": len(row_list), "errors": errors, "dry_run": True},
    )
    return batch


@transaction.atomic
def apply_import(*, batch: ImportBatch, actor: Any) -> ImportBatch:
    batch = ImportBatch.objects.select_for_update().get(pk=batch.pk)
    if batch.status != ImportBatch.Status.READY or batch.error_rows:
        raise CatalogWorkflowError("Only a successful dry-run can be applied")
    for row in batch.rows.select_for_update().filter(status=ImportRow.Status.VALID):
        item = row.normalized_data
        candidate, _ = EntityCandidate.objects.update_or_create(
            source=batch.connector.source,
            entity_type=item["entity_type"],
            external_id=item["external_id"],
            defaults={
                "proposed_data": item,
                "normalized_name": item["normalized_name"],
                "coverage_level": "D0",
                "status": EntityCandidate.Status.NEW,
                "market": str(item.get("market", ""))[:2].upper(),
                "owner": actor,
            },
        )
        row.candidate = candidate
        row.status = ImportRow.Status.APPLIED
        row.save(update_fields=("candidate", "status"))
    batch.mode = ImportBatch.Mode.APPLY
    batch.status = ImportBatch.Status.APPLIED
    batch.applied_at = timezone.now()
    batch.save(update_fields=("mode", "status", "applied_at", "updated_at"))
    enqueue_event(
        event_type="catalog.import.applied",
        aggregate_type="import_batch",
        aggregate_id=str(batch.id),
        deduplication_key=f"catalog-import:{batch.id}:applied",
        payload={"candidate_count": batch.valid_rows},
    )
    audit(
        actor=actor,
        action="catalog.import.applied",
        resource_type="import_batch",
        resource_id=str(batch.id),
    )
    return batch


def queue_counts() -> dict[str, int]:
    now = timezone.now()
    return {
        "candidates_new": EntityCandidate.objects.filter(status=EntityCandidate.Status.NEW).count(),
        "revisions_in_review": CatalogRevision.objects.filter(
            state=CatalogRevision.State.IN_REVIEW
        ).count(),
        "imports_failed": ImportBatch.objects.filter(status=ImportBatch.Status.FAILED).count(),
        "duplicates_pending": DuplicateCandidate.objects.filter(status="pending").count(),
        "sources_due": Source.objects.filter(
            Q(next_review_at__lte=now) | Q(status=Source.Status.REVIEW)
        ).count(),
    }


@transaction.atomic
def suspend_source_publications(*, source: Source, actor: Any, reason: str) -> int:
    source = Source.objects.select_for_update().get(pk=source.pk)
    source.status = Source.Status.PAUSED
    source.legal_notes = f"{source.legal_notes}\nSuspended: {reason}".strip()
    source.save(update_fields=("status", "legal_notes", "updated_at"))
    revision_ids = list(
        RevisionEvidence.objects.filter(
            source=source, revision__state=CatalogRevision.State.PUBLISHED
        ).values_list("revision_id", flat=True)
    )
    revisions = CatalogRevision.objects.filter(id__in=revision_ids)
    affected = revisions.count()
    revisions.update(state=CatalogRevision.State.SUSPENDED)
    CatalogProjection.objects.filter(revision_id__in=revision_ids).update(status="suspended")
    enqueue_event(
        event_type="catalog.source.suspended",
        aggregate_type="source",
        aggregate_id=str(source.id),
        deduplication_key=f"catalog-source-suspended:{source.id}:{content_hash(reason)}",
        payload={"affected_revisions": affected, "reason": reason},
    )
    audit(
        actor=actor,
        action="catalog.source.suspended",
        resource_type="source",
        resource_id=str(source.id),
        reason=reason,
        metadata={"affected_revisions": affected},
    )
    return affected
