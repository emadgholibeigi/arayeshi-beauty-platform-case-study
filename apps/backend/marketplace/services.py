from __future__ import annotations

import hashlib
import json
from datetime import date, timedelta
from typing import Any

from django.conf import settings
from django.db import transaction
from django.db.models import Q
from django.utils import timezone
from django.utils.text import slugify

from catalog.models import SKU, CategoryClosure, CoverageLevel
from core.crypto import redact, stable_hash
from core.services import audit, enqueue_event
from iam.models import Role, RoleAssignment
from uploads.models import QuarantinedUpload

from .models import (
    AuthenticityEvidence,
    CatalogOfferGap,
    InventoryJournal,
    Offer,
    OfferPrice,
    PriceGuardrail,
    PriceHistory,
    Seller,
    SellerApplication,
    SellerCapability,
    SellerContract,
    SellerDocument,
    SellerFeed,
    SellerFeedRun,
    SellerMember,
    StockItem,
    Warehouse,
)


class MarketplaceError(ValueError):
    pass


REQUIRED_DOCUMENTS: dict[str, set[str]] = {
    SellerApplication.LegalType.INDIVIDUAL: {
        SellerDocument.DocumentType.IDENTITY,
        SellerDocument.DocumentType.BANK,
        SellerDocument.DocumentType.SOURCE_OF_GOODS,
    },
    SellerApplication.LegalType.COMPANY: {
        SellerDocument.DocumentType.REGISTRATION,
        SellerDocument.DocumentType.TAX,
        SellerDocument.DocumentType.BANK,
        SellerDocument.DocumentType.BENEFICIAL_OWNER,
        SellerDocument.DocumentType.SOURCE_OF_GOODS,
    },
}
INVENTORY_REASON_CODES = {
    "opening_balance",
    "supplier_receipt",
    "cycle_count",
    "damage",
    "expiry",
    "warehouse_transfer",
    "feed_reconciliation",
    "manual_correction",
}


def _active_now(start: Any, end: Any) -> bool:
    now = timezone.now()
    return start <= now and (end is None or end > now)


def _seller_member(user: Any, seller: Seller, *, roles: set[str] | None = None) -> SellerMember:
    member = SellerMember.objects.filter(seller=seller, user=user, active=True).first()
    if member is None or (roles and member.role not in roles):
        raise MarketplaceError("Seller membership or role is not valid for this operation")
    return member


def _require_warehouse_scope(member: SellerMember, warehouse: Warehouse) -> None:
    if member.role in (SellerMember.Role.OWNER, SellerMember.Role.ADMIN):
        return
    scopes = {str(item) for item in member.warehouse_scopes}
    if scopes and str(warehouse.id) not in scopes:
        raise MarketplaceError("Warehouse is outside the member's assigned scope")


@transaction.atomic
def create_application(
    *,
    applicant: Any,
    legal_type: str,
    display_name: str,
    registration_country: str,
    sensitive_payload: dict[str, Any],
    requested_scopes: list[dict[str, str]],
) -> SellerApplication:
    existing = (
        SellerApplication.objects.select_for_update()
        .filter(
            applicant=applicant,
            status__in=(
                SellerApplication.Status.DRAFT,
                SellerApplication.Status.SUBMITTED,
                SellerApplication.Status.NEEDS_INFO,
                SellerApplication.Status.UNDER_REVIEW,
                SellerApplication.Status.REVALIDATION_DUE,
            ),
        )
        .first()
    )
    if existing and existing.status not in (
        SellerApplication.Status.DRAFT,
        SellerApplication.Status.NEEDS_INFO,
    ):
        raise MarketplaceError("An active seller application already exists")
    application = existing or SellerApplication(applicant=applicant)
    application.legal_type = legal_type
    application.display_name = display_name.strip()[:180]
    application.registration_country = registration_country.strip().upper()[:2]
    application.requested_scopes = requested_scopes[:100]
    application.set_sensitive_payload(sensitive_payload)
    application.lock_version += int(application.pk is not None)
    application.save()
    return application


@transaction.atomic
def attach_application_document(
    *,
    application: SellerApplication,
    actor: Any,
    upload: QuarantinedUpload,
    document_type: str,
    issuer: str,
    reference: str,
    issued_at: date | None,
    expires_at: date | None,
) -> SellerDocument:
    application = SellerApplication.objects.select_for_update().get(pk=application.pk)
    if application.applicant_id != actor.id:
        raise MarketplaceError("Application does not belong to this user")
    if application.status not in (
        SellerApplication.Status.DRAFT,
        SellerApplication.Status.NEEDS_INFO,
        SellerApplication.Status.REVALIDATION_DUE,
    ):
        raise MarketplaceError("Documents cannot be changed in the current application state")
    if upload.owner_id != actor.id or upload.status != QuarantinedUpload.Status.CLEAN:
        raise MarketplaceError("Only a clean upload owned by the applicant can be attached")
    return SellerDocument.objects.create(
        application=application,
        upload=upload,
        document_type=document_type,
        issuer=issuer.strip()[:180],
        reference_hash=(
            stable_hash(reference.strip(), purpose="seller-document-reference")
            if reference.strip()
            else ""
        ),
        issued_at=issued_at,
        expires_at=expires_at,
    )


@transaction.atomic
def submit_application(
    *, application: SellerApplication, actor: Any, contract_version: str, contract_hash: str
) -> SellerApplication:
    application = SellerApplication.objects.select_for_update().get(pk=application.pk)
    if application.applicant_id != actor.id:
        raise MarketplaceError("Application does not belong to this user")
    if application.status not in (
        SellerApplication.Status.DRAFT,
        SellerApplication.Status.NEEDS_INFO,
        SellerApplication.Status.REVALIDATION_DUE,
    ):
        raise MarketplaceError("Application cannot be submitted from its current state")
    if len(contract_hash) != 64:
        raise MarketplaceError("A versioned contract hash is required")
    present = set(application.documents.values_list("document_type", flat=True))
    missing = REQUIRED_DOCUMENTS[application.legal_type] - present
    if missing:
        missing_labels = ", ".join(sorted(missing))
        raise MarketplaceError(f"Required seller documents are missing: {missing_labels}")
    application.contract_version = contract_version[:40]
    application.contract_hash = contract_hash
    application.contract_accepted_at = timezone.now()
    application.status = SellerApplication.Status.SUBMITTED
    application.submitted_at = timezone.now()
    application.decision_reason = ""
    application.lock_version += 1
    application.save()
    enqueue_event(
        event_type="seller.application.submitted",
        aggregate_type="seller_application",
        aggregate_id=str(application.id),
        deduplication_key=f"seller-application-submitted:{application.id}:{application.lock_version}",
        payload={"applicant_id": str(actor.id), "contract_version": contract_version},
    )
    return application


@transaction.atomic
def review_document(
    *, document: SellerDocument, reviewer: Any, approve: bool, note: str
) -> SellerDocument:
    document = (
        SellerDocument.objects.select_for_update().select_related("application").get(pk=document.pk)
    )
    if document.application.applicant_id == reviewer.id:
        raise MarketplaceError("Applicant cannot review their own document")
    if document.upload.status != QuarantinedUpload.Status.CLEAN:
        raise MarketplaceError("Only malware-scanned clean documents can be verified")
    if document.expires_at and document.expires_at <= timezone.localdate():
        document.status = SellerDocument.Status.EXPIRED
        document.rejection_reason = "Document is expired"
    else:
        document.status = (
            SellerDocument.Status.VERIFIED if approve else SellerDocument.Status.REJECTED
        )
        document.rejection_reason = "" if approve else note[:500]
    document.verified_by = reviewer
    document.verified_at = timezone.now()
    document.save()
    return document


def _approval_slug(application: SellerApplication) -> str:
    base = slugify(application.display_name, allow_unicode=False) or "seller"
    return f"{base[:150]}-{str(application.id)[:8]}"


@transaction.atomic
def review_application(
    *,
    application: SellerApplication,
    reviewer: Any,
    decision: str,
    reason: str,
    corrective_action: str = "",
) -> tuple[SellerApplication, Seller | None]:
    application = SellerApplication.objects.select_for_update().get(pk=application.pk)
    if application.applicant_id == reviewer.id:
        raise MarketplaceError("Applicant cannot review their own application")
    if application.status not in (
        SellerApplication.Status.SUBMITTED,
        SellerApplication.Status.UNDER_REVIEW,
        SellerApplication.Status.REVALIDATION_DUE,
    ):
        raise MarketplaceError("Application is not reviewable")
    if decision not in {"approve", "needs_info", "reject"}:
        raise MarketplaceError("Unsupported application decision")
    application.reviewed_by = reviewer
    application.reviewed_at = timezone.now()
    application.decision_reason = reason[:500]
    application.corrective_action = corrective_action[:500]
    application.lock_version += 1
    if decision == "needs_info":
        application.status = SellerApplication.Status.NEEDS_INFO
        application.save()
        return application, None
    if decision == "reject":
        application.status = SellerApplication.Status.REJECTED
        application.save()
        return application, None

    required = REQUIRED_DOCUMENTS[application.legal_type]
    verified = set(
        application.documents.filter(status=SellerDocument.Status.VERIFIED).values_list(
            "document_type", flat=True
        )
    )
    if missing := required - verified:
        raise MarketplaceError(f"Required documents are not verified: {', '.join(sorted(missing))}")
    if not application.contract_accepted_at or len(application.contract_hash) != 64:
        raise MarketplaceError("Versioned seller contract acceptance is missing")
    seller, _ = Seller.objects.update_or_create(
        application=application,
        defaults={
            "owner": application.applicant,
            "display_name": application.display_name,
            "slug": _approval_slug(application),
            "legal_type": application.legal_type,
            "registration_country": application.registration_country,
            "status": Seller.Status.APPROVED,
            "approved_by": reviewer,
            "approved_at": timezone.now(),
            "valid_until": timezone.now() + timedelta(days=settings.SELLER_REVALIDATION_DAYS),
            "suspension_reason": "",
        },
    )
    application.status = SellerApplication.Status.APPROVED
    application.revalidation_due_at = seller.valid_until
    application.save()
    application.documents.update(seller=seller)
    SellerMember.objects.update_or_create(
        seller=seller,
        user=application.applicant,
        defaults={
            "role": SellerMember.Role.OWNER,
            "active": True,
            "accepted_at": timezone.now(),
            "revoked_at": None,
        },
    )
    seller_role = Role.objects.get(code="seller_owner")
    RoleAssignment.objects.update_or_create(
        user=application.applicant,
        role=seller_role,
        scope_type="seller",
        scope_id=str(seller.id),
        defaults={
            "granted_by": reviewer,
            "reason": "Approved Phase 4 seller application",
            "suspended_at": None,
            "valid_to": seller.valid_until,
        },
    )
    SellerContract.objects.update_or_create(
        seller=seller,
        code="marketplace-seller-terms",
        version=application.contract_version,
        defaults={
            "content_hash": application.contract_hash,
            "accepted_by": application.applicant,
            "accepted_at": application.contract_accepted_at,
            "valid_from": application.contract_accepted_at,
            "valid_to": seller.valid_until,
            "active": True,
        },
    )
    enqueue_event(
        event_type="seller.approved",
        aggregate_type="seller",
        aggregate_id=str(seller.id),
        deduplication_key=f"seller-approved:{seller.id}:{application.lock_version}",
        payload={"seller_id": str(seller.id), "owner_id": str(seller.owner_id)},
    )
    return application, seller


def _capability_target_valid(scope_type: str, scope_id: Any) -> bool:
    if scope_type == SellerCapability.ScopeType.SKU:
        return SKU.objects.filter(
            pk=scope_id,
            published_revision__isnull=False,
            product__published_revision__isnull=False,
            product__coverage_level__in=(CoverageLevel.D3, CoverageLevel.D4, CoverageLevel.D5),
        ).exists()
    if scope_type == SellerCapability.ScopeType.BRAND:
        return SKU.objects.filter(
            product__brand_id=scope_id,
            product__brand__published_revision__isnull=False,
            product__coverage_level__in=(CoverageLevel.D3, CoverageLevel.D4, CoverageLevel.D5),
        ).exists()
    if scope_type == SellerCapability.ScopeType.CATEGORY:
        return CategoryClosure.objects.filter(ancestor_id=scope_id).exists()
    return False


@transaction.atomic
def grant_capability(
    *,
    seller: Seller,
    reviewer: Any,
    scope_type: str,
    scope_id: Any,
    evidence: AuthenticityEvidence,
    valid_to: Any,
    reason: str,
) -> SellerCapability:
    seller = Seller.objects.select_for_update().get(pk=seller.pk)
    if seller.status != Seller.Status.APPROVED:
        raise MarketplaceError("Only an approved seller can receive capability")
    if not _capability_target_valid(scope_type, scope_id):
        raise MarketplaceError("Capability target is not a commerce-eligible catalog entity")
    if evidence.seller_id != seller.id or evidence.status != AuthenticityEvidence.Status.VERIFIED:
        raise MarketplaceError("Verified authenticity/source-of-goods evidence is required")
    if valid_to <= timezone.now():
        raise MarketplaceError("Capability validity must be in the future")
    capability, _ = SellerCapability.objects.update_or_create(
        seller=seller,
        scope_type=scope_type,
        scope_id=scope_id,
        defaults={
            "status": SellerCapability.Status.ACTIVE,
            "evidence": evidence,
            "valid_from": timezone.now(),
            "valid_to": valid_to,
            "approved_by": reviewer,
            "approved_at": timezone.now(),
            "decision_reason": reason[:500],
        },
    )
    return capability


def valid_capability(seller: Seller, sku: SKU) -> SellerCapability | None:
    now = timezone.now()
    category_ids = CategoryClosure.objects.filter(descendant=sku.product.category).values_list(
        "ancestor_id", flat=True
    )
    return (
        SellerCapability.objects.filter(
            seller=seller,
            status=SellerCapability.Status.ACTIVE,
            valid_from__lte=now,
        )
        .filter(Q(valid_to__isnull=True) | Q(valid_to__gt=now))
        .filter(
            Q(scope_type=SellerCapability.ScopeType.SKU, scope_id=sku.id)
            | Q(scope_type=SellerCapability.ScopeType.BRAND, scope_id=sku.product.brand_id)
            | Q(scope_type=SellerCapability.ScopeType.CATEGORY, scope_id__in=category_ids)
        )
        .select_related("evidence")
        .first()
    )


def seller_compliance_ready(seller: Seller, sku: SKU) -> tuple[bool, list[str]]:
    now = timezone.now()
    today = timezone.localdate()
    reasons: list[str] = []
    if seller.status != Seller.Status.APPROVED or (
        seller.valid_until and seller.valid_until <= now
    ):
        reasons.append("seller_not_approved")
    if (
        not SellerContract.objects.filter(
            seller=seller,
            active=True,
            valid_from__lte=now,
        )
        .filter(Q(valid_to__isnull=True) | Q(valid_to__gt=now))
        .exists()
    ):
        reasons.append("contract_not_active")
    required = REQUIRED_DOCUMENTS[seller.legal_type]
    documents = seller.documents.filter(status=SellerDocument.Status.VERIFIED).filter(
        Q(expires_at__isnull=True) | Q(expires_at__gt=today)
    )
    if required - set(documents.values_list("document_type", flat=True)):
        reasons.append("required_document_missing_or_expired")
    if valid_capability(seller, sku) is None:
        reasons.append("capability_not_active")
    return not reasons, reasons


@transaction.atomic
def create_offer(
    *,
    actor: Any,
    seller: Seller,
    sku: SKU,
    warehouse: Warehouse,
    lead_time_hours: int,
    min_order_quantity: int,
    max_order_quantity: int,
    authenticity_policy: str,
    return_policy: str,
    source_label: str,
    source_timestamp: Any,
) -> Offer:
    member = _seller_member(
        actor,
        seller,
        roles={
            SellerMember.Role.OWNER,
            SellerMember.Role.ADMIN,
            SellerMember.Role.INVENTORY,
        },
    )
    _require_warehouse_scope(member, warehouse)
    ready, reasons = seller_compliance_ready(seller, sku)
    if not ready:
        raise MarketplaceError(f"Seller is not permitted for this SKU: {', '.join(reasons)}")
    if warehouse.seller_id != seller.id or warehouse.status != Warehouse.Status.ACTIVE:
        raise MarketplaceError("Warehouse is not active for this seller")
    if sku.published_revision_id is None or sku.product.coverage_level not in (
        CoverageLevel.D3,
        CoverageLevel.D4,
        CoverageLevel.D5,
    ):
        raise MarketplaceError("Offer SKU must be published at D3 or higher")
    if source_timestamp > timezone.now() + timedelta(minutes=5):
        raise MarketplaceError("Offer source timestamp cannot be in the future")
    offer, created = Offer.objects.select_for_update().get_or_create(
        seller=seller,
        sku=sku,
        warehouse=warehouse,
        sales_channel="marketplace",
        defaults={
            "lead_time_hours": lead_time_hours,
            "min_order_quantity": min_order_quantity,
            "max_order_quantity": max_order_quantity,
            "authenticity_policy": authenticity_policy[:500],
            "return_policy": return_policy[:500],
            "source_label": source_label[:200],
            "source_timestamp": source_timestamp,
            "freshness_expires_at": source_timestamp
            + timedelta(hours=settings.OFFER_SOURCE_FRESHNESS_HOURS),
            "created_by": actor,
            "status": Offer.Status.DRAFT,
        },
    )
    if not created and offer.status in (Offer.Status.SUSPENDED, Offer.Status.ARCHIVED):
        raise MarketplaceError("A suspended or archived offer cannot be overwritten")
    return offer


def _price_guardrail(offer: Offer, currency: str) -> PriceGuardrail | None:
    return (
        PriceGuardrail.objects.filter(
            scope_type=PriceGuardrail.ScopeType.SKU,
            scope_id=offer.sku_id,
            currency=currency,
            active=True,
        ).first()
        or PriceGuardrail.objects.filter(
            scope_type=PriceGuardrail.ScopeType.CATEGORY,
            scope_id=offer.sku.product.category_id,
            currency=currency,
            active=True,
        ).first()
        or PriceGuardrail.objects.filter(
            scope_type=PriceGuardrail.ScopeType.GLOBAL,
            scope_id__isnull=True,
            currency=currency,
            active=True,
        ).first()
    )


@transaction.atomic
def schedule_price(
    *,
    actor: Any,
    offer: Offer,
    list_minor: int,
    sale_minor: int,
    tax_minor: int,
    currency: str,
    starts_at: Any,
    ends_at: Any,
    source_label: str,
    observed_at: Any,
) -> OfferPrice:
    offer = (
        Offer.objects.select_for_update()
        .select_related("seller", "sku__product__category")
        .get(pk=offer.pk)
    )
    member = _seller_member(
        actor,
        offer.seller,
        roles={
            SellerMember.Role.OWNER,
            SellerMember.Role.ADMIN,
            SellerMember.Role.INVENTORY,
        },
    )
    _require_warehouse_scope(member, offer.warehouse)
    if sale_minor <= 0 or list_minor < sale_minor or tax_minor < 0:
        raise MarketplaceError("Price components are invalid")
    if currency not in {"IRR", "USD", "EUR", "AED"}:
        raise MarketplaceError("Currency is not enabled")
    if ends_at is not None and ends_at <= starts_at:
        raise MarketplaceError("Price end must be after start")
    overlap = OfferPrice.objects.filter(
        offer=offer,
        status__in=(
            OfferPrice.Status.PENDING_REVIEW,
            OfferPrice.Status.SCHEDULED,
            OfferPrice.Status.ACTIVE,
        ),
    )
    if ends_at is not None:
        overlap = overlap.filter(starts_at__lt=ends_at)
    overlap = overlap.filter(Q(ends_at__isnull=True) | Q(ends_at__gt=starts_at))
    if overlap.exists():
        raise MarketplaceError("Offer price windows cannot overlap")
    guardrail = _price_guardrail(offer, currency)
    review_required = guardrail is None
    if guardrail:
        discount_bps = int((list_minor - sale_minor) * 10000 / max(list_minor, 1))
        if not guardrail.min_minor <= sale_minor <= guardrail.max_minor:
            review_required = True
        if discount_bps > guardrail.max_discount_bps:
            review_required = True
        previous = offer.prices.filter(
            status__in=(OfferPrice.Status.ACTIVE, OfferPrice.Status.SUPERSEDED)
        ).first()
        if previous:
            change_bps = int(abs(sale_minor - previous.sale_minor) * 10000 / previous.sale_minor)
            if change_bps > guardrail.max_change_bps:
                review_required = True
    price = OfferPrice.objects.create(
        offer=offer,
        list_minor=list_minor,
        sale_minor=sale_minor,
        tax_minor=tax_minor,
        currency=currency,
        starts_at=starts_at,
        ends_at=ends_at,
        funding="seller",
        source_label=source_label[:200],
        observed_at=observed_at,
        status=OfferPrice.Status.PENDING_REVIEW,
        outlier_status=(
            OfferPrice.OutlierStatus.REVIEW_REQUIRED
            if review_required
            else OfferPrice.OutlierStatus.CLEAR
        ),
        created_by=actor,
    )
    PriceHistory.objects.create(
        offer=offer,
        price=price,
        event_type="submitted",
        list_minor=list_minor,
        sale_minor=sale_minor,
        currency=currency,
        valid_at=starts_at,
        source_label=source_label[:200],
        actor=actor,
    )
    offer.status = Offer.Status.PENDING_REVIEW
    offer.lock_version += 1
    offer.save(update_fields=("status", "lock_version", "updated_at"))
    return price


@transaction.atomic
def review_price(*, price: OfferPrice, reviewer: Any, approve: bool, note: str) -> OfferPrice:
    price = OfferPrice.objects.select_for_update().select_related("offer").get(pk=price.pk)
    if price.created_by_id == reviewer.id:
        raise MarketplaceError("Price creator cannot approve the same price")
    if price.status != OfferPrice.Status.PENDING_REVIEW:
        raise MarketplaceError("Price is not awaiting review")
    price.reviewed_by = reviewer
    price.reviewed_at = timezone.now()
    price.review_note = note[:500]
    if approve:
        price.status = (
            OfferPrice.Status.ACTIVE
            if price.starts_at <= timezone.now()
            else OfferPrice.Status.SCHEDULED
        )
        if price.outlier_status == OfferPrice.OutlierStatus.REVIEW_REQUIRED:
            price.outlier_status = OfferPrice.OutlierStatus.APPROVED
    else:
        price.status = OfferPrice.Status.REJECTED
        price.outlier_status = OfferPrice.OutlierStatus.REJECTED
    price.save()
    PriceHistory.objects.create(
        offer=price.offer,
        price=price,
        event_type="approved" if approve else "rejected",
        list_minor=price.list_minor,
        sale_minor=price.sale_minor,
        currency=price.currency,
        valid_at=timezone.now(),
        source_label=price.source_label,
        actor=reviewer,
    )
    return price


@transaction.atomic
def ensure_stock(
    *, actor: Any, seller: Seller, warehouse: Warehouse, sku: SKU, source_label: str
) -> StockItem:
    member = _seller_member(
        actor,
        seller,
        roles={
            SellerMember.Role.OWNER,
            SellerMember.Role.ADMIN,
            SellerMember.Role.INVENTORY,
        },
    )
    _require_warehouse_scope(member, warehouse)
    if warehouse.seller_id != seller.id:
        raise MarketplaceError("Warehouse is outside seller scope")
    stock, _ = StockItem.objects.get_or_create(
        warehouse=warehouse,
        sku=sku,
        defaults={
            "source_label": source_label[:200],
            "source_timestamp": timezone.now(),
            "freshness_expires_at": timezone.now()
            + timedelta(hours=settings.INVENTORY_FRESHNESS_HOURS),
        },
    )
    return stock


@transaction.atomic
def adjust_inventory(
    *,
    actor: Any,
    stock_item: StockItem,
    on_hand_delta: int,
    damaged_delta: int,
    reason_code: str,
    reference_type: str,
    reference_id: str,
    idempotency_key: str,
    source_label: str,
    source_timestamp: Any,
) -> InventoryJournal:
    stock = (
        StockItem.objects.select_for_update()
        .select_related("warehouse__seller")
        .get(pk=stock_item.pk)
    )
    member = _seller_member(
        actor,
        stock.warehouse.seller,
        roles={
            SellerMember.Role.OWNER,
            SellerMember.Role.ADMIN,
            SellerMember.Role.INVENTORY,
        },
    )
    _require_warehouse_scope(member, stock.warehouse)
    existing = InventoryJournal.objects.filter(
        stock_item=stock, idempotency_key=idempotency_key
    ).first()
    if existing:
        if (
            existing.on_hand_delta != on_hand_delta
            or existing.damaged_delta != damaged_delta
            or existing.reference_id != reference_id
        ):
            raise MarketplaceError("Inventory idempotency key was reused with another payload")
        return existing
    if reason_code not in INVENTORY_REASON_CODES:
        raise MarketplaceError("Inventory adjustment reason is not allowed")
    new_on_hand = stock.on_hand + on_hand_delta
    new_damaged = stock.damaged + damaged_delta
    if new_on_hand < 0 or new_damaged < 0:
        raise MarketplaceError("Inventory balance cannot become negative")
    if stock.reserved + new_damaged > new_on_hand:
        raise MarketplaceError("Inventory adjustment would violate active reservation balances")
    stock.on_hand = new_on_hand
    stock.damaged = new_damaged
    stock.version += 1
    stock.source_label = source_label[:200]
    stock.source_timestamp = source_timestamp
    stock.freshness_expires_at = source_timestamp + timedelta(
        hours=settings.INVENTORY_FRESHNESS_HOURS
    )
    stock.save()
    return InventoryJournal.objects.create(
        stock_item=stock,
        event_type=(
            InventoryJournal.EventType.DAMAGE
            if damaged_delta
            else InventoryJournal.EventType.ADJUSTMENT
        ),
        on_hand_delta=on_hand_delta,
        damaged_delta=damaged_delta,
        reserved_delta=0,
        on_hand_after=stock.on_hand,
        reserved_after=stock.reserved,
        damaged_after=stock.damaged,
        available_after=stock.available,
        reason_code=reason_code,
        reference_type=reference_type[:60],
        reference_id=reference_id[:120],
        idempotency_key=idempotency_key[:128],
        source_label=source_label[:200],
        source_timestamp=source_timestamp,
        actor=actor,
    )


@transaction.atomic
def activate_offer(*, offer: Offer, reviewer: Any, note: str) -> Offer:
    offer = (
        Offer.objects.select_for_update().select_related("seller", "sku__product").get(pk=offer.pk)
    )
    if offer.created_by_id == reviewer.id:
        raise MarketplaceError("Offer creator cannot activate the same offer")
    ready, reasons = seller_compliance_ready(offer.seller, offer.sku)
    now = timezone.now()
    price = (
        offer.prices.filter(
            status=OfferPrice.Status.ACTIVE,
            starts_at__lte=now,
        )
        .filter(Q(ends_at__isnull=True) | Q(ends_at__gt=now))
        .first()
    )
    stock = StockItem.objects.filter(warehouse=offer.warehouse, sku=offer.sku).first()
    if not ready:
        raise MarketplaceError(f"Offer compliance failed: {', '.join(reasons)}")
    if price is None:
        raise MarketplaceError("An approved current price is required")
    if stock is None or stock.freshness_expires_at <= now or stock.available <= 0:
        raise MarketplaceError("Fresh available inventory is required")
    if offer.freshness_expires_at <= now:
        raise MarketplaceError("Offer source data is stale")
    offer.status = Offer.Status.ACTIVE
    offer.reviewed_by = reviewer
    offer.reviewed_at = now
    offer.suspension_reason = ""
    offer.lock_version += 1
    offer.save()
    enqueue_event(
        event_type="offer.activated",
        aggregate_type="offer",
        aggregate_id=str(offer.id),
        deduplication_key=f"offer-activated:{offer.id}:{offer.lock_version}",
        payload={"seller_id": str(offer.seller_id), "sku_id": str(offer.sku_id)},
    )
    return offer


@transaction.atomic
def suspend_seller(*, seller: Seller, actor: Any, reason: str) -> Seller:
    seller = Seller.objects.select_for_update().get(pk=seller.pk)
    seller.status = Seller.Status.SUSPENDED
    seller.suspension_reason = reason[:500]
    seller.lock_version += 1
    seller.save()
    seller.offers.exclude(status=Offer.Status.ARCHIVED).update(
        status=Offer.Status.SUSPENDED,
        suspension_reason=reason[:500],
        updated_at=timezone.now(),
    )
    seller.capabilities.filter(status=SellerCapability.Status.ACTIVE).update(
        status=SellerCapability.Status.SUSPENDED,
        decision_reason=reason[:500],
        updated_at=timezone.now(),
    )
    seller.feeds.filter(status=SellerFeed.Status.ACTIVE).update(
        status=SellerFeed.Status.PAUSED, updated_at=timezone.now()
    )
    RoleAssignment.objects.filter(scope_type="seller", scope_id=str(seller.id)).update(
        suspended_at=timezone.now()
    )
    enqueue_event(
        event_type="seller.suspended",
        aggregate_type="seller",
        aggregate_id=str(seller.id),
        deduplication_key=f"seller-suspended:{seller.id}:{seller.lock_version}",
        payload={"reason": reason},
    )
    return seller


@transaction.atomic
def revalidate_seller(*, seller: Seller, reviewer: Any, note: str) -> Seller:
    seller = Seller.objects.select_for_update().select_related("application").get(pk=seller.pk)
    if seller.owner_id == reviewer.id:
        raise MarketplaceError("Seller owner cannot perform their own revalidation")
    if seller.status not in (Seller.Status.APPROVED, Seller.Status.REVALIDATION_DUE):
        raise MarketplaceError("Suspended or terminated sellers require a separate appeal decision")
    now = timezone.now()
    today = timezone.localdate()
    required = REQUIRED_DOCUMENTS[seller.legal_type]
    verified = set(
        seller.documents.filter(status=SellerDocument.Status.VERIFIED)
        .filter(Q(expires_at__isnull=True) | Q(expires_at__gt=today))
        .values_list("document_type", flat=True)
    )
    if missing := required - verified:
        raise MarketplaceError(
            f"Revalidation documents are missing or expired: {', '.join(sorted(missing))}"
        )
    if (
        not SellerContract.objects.filter(seller=seller, active=True, valid_from__lte=now)
        .filter(Q(valid_to__isnull=True) | Q(valid_to__gt=now))
        .exists()
    ):
        raise MarketplaceError("An active seller contract is required for revalidation")
    seller.status = Seller.Status.APPROVED
    seller.valid_until = now + timedelta(days=settings.SELLER_REVALIDATION_DAYS)
    seller.approved_by = reviewer
    seller.approved_at = now
    seller.suspension_reason = ""
    seller.lock_version += 1
    seller.save()
    seller.application.status = SellerApplication.Status.APPROVED
    seller.application.revalidation_due_at = seller.valid_until
    seller.application.reviewed_by = reviewer
    seller.application.reviewed_at = now
    seller.application.decision_reason = note[:500]
    seller.application.lock_version += 1
    seller.application.save()
    RoleAssignment.objects.filter(
        scope_type="seller", scope_id=str(seller.id), suspended_at__isnull=True
    ).update(valid_to=seller.valid_until)
    enqueue_event(
        event_type="seller.revalidated",
        aggregate_type="seller",
        aggregate_id=str(seller.id),
        deduplication_key=f"seller-revalidated:{seller.id}:{seller.lock_version}",
        payload={"valid_until": seller.valid_until.isoformat()},
    )
    return seller


def current_price(offer: Offer) -> OfferPrice | None:
    now = timezone.now()
    return (
        offer.prices.filter(status=OfferPrice.Status.ACTIVE, starts_at__lte=now)
        .filter(Q(ends_at__isnull=True) | Q(ends_at__gt=now))
        .first()
    )


def offer_public_payload(offer: Offer) -> dict[str, Any]:
    now = timezone.now()
    price = current_price(offer)
    stock = StockItem.objects.filter(warehouse=offer.warehouse, sku=offer.sku).first()
    compliant, reasons = seller_compliance_ready(offer.seller, offer.sku)
    if offer.status != Offer.Status.ACTIVE:
        reasons.append("offer_not_active")
    if offer.freshness_expires_at <= now:
        reasons.append("offer_stale")
    if price is None:
        reasons.append("price_missing_or_expired")
    elif price.observed_at + timedelta(hours=settings.OFFER_PRICE_FRESHNESS_HOURS) <= now:
        reasons.append("price_stale")
    if stock is None or stock.freshness_expires_at <= now:
        reasons.append("inventory_missing_or_stale")
    elif stock.available <= 0:
        reasons.append("out_of_stock")
    purchaseable = compliant and not reasons
    final_minor = price.sale_minor + price.tax_minor if price else None
    score = 0
    if purchaseable and price:
        score = max(0, 1_000_000_000 - price.sale_minor - price.tax_minor) + int(
            offer.seller.service_score * 1000
        )
        score += max(0, 168 - offer.lead_time_hours) * 100
    return {
        "id": str(offer.id),
        "seller": {
            "id": str(offer.seller_id),
            "slug": offer.seller.slug,
            "display_name": offer.seller.display_name,
            "service_score": str(offer.seller.service_score),
            "authenticity_score": str(offer.seller.authenticity_score),
        },
        "sku": {
            "id": str(offer.sku_id),
            "code": offer.sku.code,
            "name": offer.sku.name,
            "shade_name": offer.sku.shade_name,
        },
        "warehouse": {"id": str(offer.warehouse_id), "name": offer.warehouse.name},
        "price": (
            {
                "list_minor": price.list_minor,
                "sale_minor": price.sale_minor,
                "tax_minor": price.tax_minor,
                "final_minor": final_minor,
                "currency": price.currency,
                "starts_at": price.starts_at,
                "ends_at": price.ends_at,
                "observed_at": price.observed_at,
            }
            if price
            else None
        ),
        "available": stock.available if stock and stock.freshness_expires_at > now else 0,
        "inventory_updated_at": stock.source_timestamp if stock else None,
        "offer_updated_at": offer.source_timestamp,
        "lead_time_hours": offer.lead_time_hours,
        "authenticity_policy": offer.authenticity_policy,
        "return_policy": offer.return_policy,
        "purchaseable": purchaseable,
        "unavailable_reasons": sorted(set(reasons)),
        "selection_score": score,
        "selection_explanation": (
            "قیمت نهایی، موجودی تازه، SLA و امتیاز فروشنده"
            if purchaseable
            else "این آفر تا رفع کنترل‌های اعلام‌شده قابل خرید نیست"
        ),
    }


def public_offers_for_product(slug: str) -> dict[str, Any]:
    offers = list(
        Offer.objects.filter(sku__product__slug=slug, status=Offer.Status.ACTIVE)
        .select_related("seller", "sku", "warehouse", "sku__product__brand")
        .prefetch_related("prices")
    )
    payloads = [offer_public_payload(item) for item in offers]
    payloads.sort(
        key=lambda item: (
            not item["purchaseable"],
            -(item["selection_score"] or 0),
            item["price"]["final_minor"] if item["price"] else 10**30,
        )
    )
    return {
        "product_slug": slug,
        "selected_offer_id": (
            payloads[0]["id"] if payloads and payloads[0]["purchaseable"] else None
        ),
        "selection_policy": "offer-confidence-v1",
        "offers": payloads,
        "capabilities": {
            "price": any(item["price"] is not None for item in payloads),
            "inventory": any(item["inventory_updated_at"] is not None for item in payloads),
            "seller": bool(payloads),
        },
    }


def commerce_summary(product_ids: list[str]) -> dict[str, dict[str, Any]]:
    offers = Offer.objects.filter(
        sku__product_id__in=product_ids, status=Offer.Status.ACTIVE
    ).select_related("seller", "sku__product", "warehouse")
    result: dict[str, list[dict[str, Any]]] = {}
    for offer in offers:
        result.setdefault(str(offer.sku.product_id), []).append(offer_public_payload(offer))
    summaries: dict[str, dict[str, Any]] = {}
    for product_id, values in result.items():
        purchaseable = [item for item in values if item["purchaseable"] and item["price"]]
        summaries[product_id] = {
            "offer_count": len(values),
            "seller_count": len({item["seller"]["id"] for item in values}),
            "in_stock": bool(purchaseable),
            "price_min": min((item["price"]["final_minor"] for item in purchaseable), default=None),
            "currency": purchaseable[0]["price"]["currency"] if purchaseable else None,
            "fastest_shipping_hours": min(
                (item["lead_time_hours"] for item in purchaseable), default=None
            ),
        }
    return summaries


@transaction.atomic
def ingest_feed_rows(
    *, feed: SellerFeed, actor: Any, rows: list[dict[str, Any]], idempotency_key: str
) -> SellerFeedRun:
    _seller_member(
        actor,
        feed.seller,
        roles={
            SellerMember.Role.OWNER,
            SellerMember.Role.ADMIN,
            SellerMember.Role.INVENTORY,
        },
    )
    canonical = json.dumps(rows, sort_keys=True, separators=(",", ":"), default=str)
    checksum = hashlib.sha256(canonical.encode()).hexdigest()
    existing = SellerFeedRun.objects.filter(feed=feed, idempotency_key=idempotency_key).first()
    if existing:
        if existing.checksum_sha256 != checksum:
            raise MarketplaceError("Feed idempotency key was reused with different rows")
        return existing
    if not rows or len(rows) > 1000:
        raise MarketplaceError("Feed must contain between 1 and 1000 rows")
    source_timestamp = timezone.now()
    run = SellerFeedRun.objects.create(
        feed=feed,
        idempotency_key=idempotency_key,
        checksum_sha256=checksum,
        source_timestamp=source_timestamp,
        received_rows=len(rows),
    )
    errors: list[dict[str, Any]] = []
    applied = gaps = 0
    for position, row in enumerate(rows, start=1):
        sku = None
        if row.get("gtin"):
            sku = SKU.objects.filter(
                gtin=str(row["gtin"]), published_revision__isnull=False
            ).first()
        if sku is None and row.get("sku_code"):
            sku = SKU.objects.filter(
                code=str(row["sku_code"]), published_revision__isnull=False
            ).first()
        if sku is None:
            CatalogOfferGap.objects.create(
                seller=feed.seller,
                feed_run=run,
                external_sku=str(row.get("external_sku", row.get("sku_code", "")))[:180],
                barcode=str(row.get("gtin", ""))[:120],
                product_name=str(row.get("product_name", "قلم ناشناخته"))[:300],
                source_payload=redact(row),
                due_at=timezone.now() + timedelta(hours=settings.MARKETPLACE_GAP_SLA_HOURS),
            )
            gaps += 1
            continue
        try:
            warehouse = Warehouse.objects.get(
                seller=feed.seller, code=str(row["warehouse_code"]), status=Warehouse.Status.ACTIVE
            )
            offer = create_offer(
                actor=actor,
                seller=feed.seller,
                sku=sku,
                warehouse=warehouse,
                lead_time_hours=int(row.get("lead_time_hours", 24)),
                min_order_quantity=int(row.get("min_order_quantity", 1)),
                max_order_quantity=int(row.get("max_order_quantity", 10)),
                authenticity_policy=str(row.get("authenticity_policy", "تضمین اصالت فروشنده")),
                return_policy=str(row.get("return_policy", "طبق سیاست پلتفرم")),
                source_label=f"feed:{feed.id}",
                source_timestamp=source_timestamp,
            )
            stock = ensure_stock(
                actor=actor,
                seller=feed.seller,
                warehouse=warehouse,
                sku=sku,
                source_label=f"feed:{feed.id}",
            )
            target_on_hand = int(row.get("on_hand", stock.on_hand))
            target_damaged = int(row.get("damaged", stock.damaged))
            adjust_inventory(
                actor=actor,
                stock_item=stock,
                on_hand_delta=target_on_hand - stock.on_hand,
                damaged_delta=target_damaged - stock.damaged,
                reason_code="feed_reconciliation",
                reference_type="seller_feed_run",
                reference_id=str(run.id),
                idempotency_key=f"{idempotency_key}:stock:{position}",
                source_label=f"feed:{feed.id}",
                source_timestamp=source_timestamp,
            )
            if row.get("sale_minor") is not None:
                schedule_price(
                    actor=actor,
                    offer=offer,
                    list_minor=int(row.get("list_minor", row["sale_minor"])),
                    sale_minor=int(row["sale_minor"]),
                    tax_minor=int(row.get("tax_minor", 0)),
                    currency=str(row.get("currency", "IRR")),
                    starts_at=source_timestamp,
                    ends_at=None,
                    source_label=f"feed:{feed.id}",
                    observed_at=source_timestamp,
                )
            applied += 1
        except (MarketplaceError, Warehouse.DoesNotExist, KeyError, TypeError, ValueError) as error:
            errors.append({"row": position, "message": str(error)[:300]})
    run.applied_rows = applied
    run.gap_rows = gaps
    run.error_rows = len(errors)
    run.errors = errors[:100]
    run.status = (
        SellerFeedRun.Status.SUCCEEDED if not errors and not gaps else SellerFeedRun.Status.PARTIAL
    )
    run.completed_at = timezone.now()
    run.save()
    feed.last_success_at = timezone.now() if applied else feed.last_success_at
    feed.consecutive_failures = 0 if applied else feed.consecutive_failures + 1
    feed.status = SellerFeed.Status.ACTIVE if applied else SellerFeed.Status.DEGRADED
    feed.save()
    return run


def inventory_invariant(stock: StockItem) -> bool:
    journal = stock.journal.order_by("created_at", "id")
    if not journal.exists():
        return stock.on_hand == stock.reserved == stock.damaged == 0
    latest = journal.last()
    assert latest is not None
    return (
        latest.on_hand_after == stock.on_hand
        and latest.reserved_after == stock.reserved
        and latest.damaged_after == stock.damaged
        and latest.available_after == stock.available
        and stock.reserved + stock.damaged <= stock.on_hand
    )


def dashboard_payload(seller: Seller) -> dict[str, Any]:
    now = timezone.now()
    stock = StockItem.objects.filter(warehouse__seller=seller)
    offers = seller.offers.all()
    return {
        "seller": {
            "id": str(seller.id),
            "display_name": seller.display_name,
            "status": seller.status,
        },
        "offers": offers.count(),
        "active_offers": offers.filter(status=Offer.Status.ACTIVE).count(),
        "pending_offers": offers.filter(status=Offer.Status.PENDING_REVIEW).count(),
        "stock_items": stock.count(),
        "low_stock": sum(item.available <= item.reorder_point for item in stock),
        "stale_stock": stock.filter(freshness_expires_at__lte=now).count(),
        "document_expiry": seller.documents.filter(
            status=SellerDocument.Status.VERIFIED,
            expires_at__lte=timezone.localdate() + timedelta(days=30),
        ).count(),
        "open_catalog_gaps": seller.catalog_gaps.filter(status=CatalogOfferGap.Status.OPEN).count(),
        "scorecard": {
            "authenticity": str(seller.authenticity_score),
            "service": str(seller.service_score),
            "risk_tier": seller.risk_tier,
        },
        "financial_metrics": None,
        "financial_notice": "سفارش، درآمد و تسویه پس از فعال‌شدن فاز ۵/۶ محاسبه می‌شوند.",
    }


def audit_marketplace(
    *,
    actor: Any,
    action: str,
    resource: Any,
    request: Any,
    reason: str = "",
    metadata: dict[str, Any] | None = None,
) -> None:
    audit(
        actor=actor,
        action=action,
        resource_type=resource.__class__.__name__.lower(),
        resource_id=str(resource.pk),
        request=request,
        reason=reason,
        metadata=metadata,
    )
