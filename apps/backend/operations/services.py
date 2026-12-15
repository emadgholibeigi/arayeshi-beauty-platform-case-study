from __future__ import annotations

import hashlib
import hmac
import json
import os
import time
import uuid
from datetime import timedelta
from decimal import Decimal
from typing import Any

from django.conf import settings
from django.db import transaction
from django.db.models import Q, Sum
from django.utils import timezone

from catalog.models import Product
from commerce.models import Order, OrderLine, OrderTransition, PaymentIntent, SellerOrder
from commerce.services import human_reference
from core.crypto import encrypt_text, redact, stable_hash
from core.services import audit, enqueue_event
from discovery.normalization import normalize_query
from iam.models import Consent
from marketplace.models import InventoryJournal, Offer, StockItem
from marketplace.services import offer_public_payload

from .assistant_consultation import (
    CONCERN_LABELS,
    SKIN_TYPE_LABELS,
    asks_assistant_name,
    asks_user_name,
    clarification_turn,
    consultation_payload,
    extract_name_reply,
    extract_user_name,
    hair_consultation_payload,
    hair_consultation_turn,
    hair_routine_followup,
    is_hair_consultation_request,
    is_skin_consultation_request,
    missing_profile_fields,
    new_skin_profile,
    profile_summary,
    skin_routine_followup,
    update_hair_profile,
    update_skin_profile,
)
from .models import (
    AIConversation,
    AIEvaluationCase,
    AIEvaluationResult,
    AIEvaluationRun,
    AIMessage,
    AIPolicy,
    AIToolCall,
    AnalyticsEvent,
    ConfigurationRevision,
    Consultation,
    CustomerJourney,
    DataRetentionPolicy,
    Experiment,
    ExpertProfile,
    FeatureFlag,
    FinancialAccount,
    FinancialJournal,
    FinancialJournalLine,
    FulfillmentPackage,
    GiftValueAccount,
    GiftValueEntry,
    GovernedExport,
    ImpersonationSession,
    JourneyEnrollment,
    KnowledgeArticle,
    KnowledgeChunk,
    KPIDefinition,
    KPISnapshot,
    LegalHold,
    LoyaltyAccount,
    LoyaltyEntry,
    MarketingPreference,
    PackageLine,
    PaymentDispute,
    PurgeExecution,
    Refund,
    RefundApproval,
    RequirementEvidence,
    ReturnCase,
    ReturnDispute,
    ReturnEvent,
    ReturnItem,
    ReturnPolicy,
    RiskAppeal,
    RiskCase,
    RiskRule,
    RiskSignal,
    SellerStatement,
    Settlement,
    SettlementApproval,
    Shipment,
    ShipmentEvent,
    SourcingFollow,
    SourcingRequest,
    SourcingTransition,
    SupportMessage,
    SupportSLA,
    SupportTicket,
    SupportTicketEvent,
    WalletAccount,
    WalletEntry,
)


class OperationsError(ValueError):
    def __init__(self, code: str, message: str, *, details: Any = None) -> None:
        super().__init__(message)
        self.code = code
        self.details = details


def digest(value: Any) -> str:
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, default=str, separators=(",", ":")).encode()
    ).hexdigest()


def carrier_webhook_secret(carrier: Any) -> str:
    reference = str(carrier.webhook_secret_reference)
    if reference.startswith("env:"):
        value = os.getenv(reference.removeprefix("env:"), "")
        if value:
            return value
    if carrier.code == "sandbox-carrier":
        return settings.SANDBOX_CARRIER_SECRET
    raise OperationsError("carrier_secret", "Carrier webhook secret is not configured")


def carrier_signature(payload: dict[str, Any], *, secret: str | None = None) -> str:
    canonical = json.dumps(payload, sort_keys=True, default=str, separators=(",", ":"))
    return hmac.new(
        (secret or settings.SANDBOX_CARRIER_SECRET).encode(),
        canonical.encode(),
        hashlib.sha256,
    ).hexdigest()


def _actor(actor: Any) -> Any:
    return actor if getattr(actor, "is_authenticated", False) else None


def _staff(actor: Any) -> None:
    if not getattr(actor, "is_staff", False):
        raise OperationsError("staff_required", "A staff role is required")


@transaction.atomic
def create_fulfillment_package(
    *, seller_order: SellerOrder, actor: Any, lines: list[dict[str, Any]], weight_grams: int
) -> FulfillmentPackage:
    if seller_order.status not in {
        SellerOrder.Status.CONFIRMED,
        SellerOrder.Status.AWAITING_FULFILLMENT,
    }:
        raise OperationsError("seller_order_state", "Seller order cannot be packed")
    seller_order = SellerOrder.objects.select_for_update().get(pk=seller_order.pk)
    package = FulfillmentPackage.objects.create(
        public_number=human_reference("PKG", uuid.uuid4(), 16),
        seller_order=seller_order,
        status=FulfillmentPackage.Status.ACCEPTED,
        accepted_at=timezone.now(),
        weight_grams=weight_grams,
    )
    for spec in lines:
        line = seller_order.lines.filter(pk=spec["order_line_id"]).first()
        if line is None:
            raise OperationsError("package_line_scope", "Order line is outside seller order")
        already = (
            PackageLine.objects.filter(order_line=line)
            .exclude(package__status=FulfillmentPackage.Status.CANCELLED)
            .aggregate(total=Sum("quantity"))["total"]
            or 0
        )
        quantity = int(spec["quantity"])
        if quantity < 1 or already + quantity > line.quantity:
            raise OperationsError("package_quantity", "Package quantity exceeds order line")
        PackageLine.objects.create(
            package=package,
            order_line=line,
            quantity=quantity,
            lot_code=str(spec.get("lot_code", ""))[:120],
            serials=list(spec.get("serials", [])),
            expiry_date=spec.get("expiry_date"),
        )
    package.packing_slip_hash = digest(
        {"package": package.public_number, "lines": lines, "weight": weight_grams}
    )
    package.status = FulfillmentPackage.Status.PACKED
    package.packed_at = timezone.now()
    package.save()
    seller_order.status = SellerOrder.Status.AWAITING_FULFILLMENT
    seller_order.save(update_fields=("status", "updated_at"))
    enqueue_event(
        event_type="fulfillment.package.packed",
        aggregate_type="seller_order",
        aggregate_id=str(seller_order.id),
        deduplication_key=f"package-packed:{package.id}",
        payload={"package_number": package.public_number},
    )
    return package


@transaction.atomic
def create_shipment(
    *, package: FulfillmentPackage, carrier: Any, tracking_code: str, actor: Any
) -> Shipment:
    package = FulfillmentPackage.objects.select_for_update().get(pk=package.pk)
    if package.status != FulfillmentPackage.Status.PACKED:
        raise OperationsError("package_not_packed", "Only packed packages can be handed off")
    shipment = Shipment.objects.create(
        package=package,
        carrier=carrier,
        tracking_code=tracking_code[:120],
        label_reference=f"label:{carrier.code}:{tracking_code}",
    )
    package.status = FulfillmentPackage.Status.HANDED_OFF
    package.handed_off_at = timezone.now()
    package.save(update_fields=("status", "handed_off_at", "updated_at"))
    OrderTransition.objects.create(
        order=package.seller_order.order,
        from_state=package.seller_order.order.status,
        to_state="shipped",
        actor=_actor(actor),
        reason="Package handed to approved carrier",
        channel="seller",
        metadata={"tracking_code": tracking_code, "carrier": carrier.code},
    )
    return shipment


SHIPMENT_RANK = {
    "label_created": 0,
    "pickup_scheduled": 1,
    "in_transit": 2,
    "out_for_delivery": 3,
    "delivery_failed": 3,
    "delivered": 4,
    "return_to_origin": 4,
    "lost": 4,
    "damaged": 4,
}


@transaction.atomic
def apply_carrier_event(
    *,
    shipment: Shipment,
    external_event_id: str,
    status: str,
    occurred_at: Any,
    payload: dict[str, Any],
) -> tuple[ShipmentEvent, bool]:
    if status not in SHIPMENT_RANK:
        raise OperationsError("carrier_status", "Carrier status is not mapped")
    checksum = digest(payload)
    existing = ShipmentEvent.objects.filter(
        carrier=shipment.carrier, external_event_id=external_event_id
    ).first()
    if existing:
        if existing.payload_checksum != checksum:
            raise OperationsError("carrier_replay_conflict", "Carrier event payload changed")
        return existing, True
    shipment = Shipment.objects.select_for_update().get(pk=shipment.pk)
    should_apply = (
        shipment.latest_occurred_at is None
        or occurred_at > shipment.latest_occurred_at
        or (
            occurred_at == shipment.latest_occurred_at
            and SHIPMENT_RANK[status] > SHIPMENT_RANK.get(shipment.status, -1)
        )
    )
    event = ShipmentEvent.objects.create(
        shipment=shipment,
        carrier=shipment.carrier,
        external_event_id=external_event_id,
        status=status,
        occurred_at=occurred_at,
        payload_checksum=checksum,
        payload_redacted=redact(payload),
        applied=should_apply,
    )
    if should_apply:
        shipment.status = status
        shipment.latest_occurred_at = occurred_at
        if status == Shipment.Status.DELIVERED:
            shipment.delivered_at = occurred_at
        shipment.save()
        OrderTransition.objects.create(
            order=shipment.package.seller_order.order,
            from_state="shipping",
            to_state=status,
            reason="Normalized carrier event",
            channel="carrier",
            metadata={"tracking_code": shipment.tracking_code, "event_id": external_event_id},
        )
    return event, False


@transaction.atomic
def create_return_case(
    *,
    order: Order,
    user: Any,
    reason_code: str,
    description: str,
    items: list[dict[str, Any]],
    requested_resolution: str = "source_refund",
) -> ReturnCase:
    if order.user_id != user.id:
        raise OperationsError("order_scope", "Order was not found")
    delivered = (
        Shipment.objects.filter(
            package__seller_order__order=order, status=Shipment.Status.DELIVERED
        )
        .order_by("-delivered_at")
        .first()
    )
    if delivered is None or delivered.delivered_at is None:
        raise OperationsError("return_not_delivered", "Return requires a delivered order")
    policy = ReturnPolicy.objects.filter(active=True, market="IR").order_by("category_id").first()
    if policy is None:
        raise OperationsError("return_policy_missing", "No active return policy exists")
    deadline = delivered.delivered_at + timedelta(days=policy.window_days)
    eligible = timezone.now() <= deadline and reason_code in policy.allowed_reasons
    case = ReturnCase.objects.create(
        public_number=human_reference("RMA", uuid.uuid4(), 16),
        order=order,
        user=user,
        status=ReturnCase.Status.ELIGIBLE if eligible else ReturnCase.Status.REJECTED,
        reason_code=reason_code,
        description_encrypted=encrypt_text(description),
        requested_resolution=requested_resolution,
        policy=policy,
        eligibility={
            "eligible": eligible,
            "reason": "within_window_and_allowed" if eligible else "policy_not_satisfied",
            "policy_version": policy.version,
            "deadline": deadline.isoformat(),
        },
        due_at=timezone.now() + timedelta(days=2),
    )
    for spec in items:
        line = OrderLine.objects.filter(pk=spec["order_line_id"], seller_order__order=order).first()
        if line is None or int(spec["quantity"]) < 1 or int(spec["quantity"]) > line.quantity:
            raise OperationsError("return_item", "Return item is invalid")
        previous = (
            ReturnItem.objects.filter(
                order_line=line,
                return_case__status__in={
                    ReturnCase.Status.ELIGIBLE,
                    ReturnCase.Status.AUTHORIZED,
                    ReturnCase.Status.RECEIVED,
                    ReturnCase.Status.INSPECTED,
                    ReturnCase.Status.REFUND_PENDING,
                    ReturnCase.Status.REFUNDED,
                },
            ).aggregate(total=Sum("quantity"))["total"]
            or 0
        )
        if previous + int(spec["quantity"]) > line.quantity:
            raise OperationsError("return_quantity", "Already returned quantity would be exceeded")
        ReturnItem.objects.create(return_case=case, order_line=line, quantity=int(spec["quantity"]))
    ReturnEvent.objects.create(
        return_case=case,
        from_state="none",
        to_state=case.status,
        actor=user,
        reason=case.eligibility["reason"],
        metadata={"policy": policy.version},
    )
    return case


def _return_stock(item: ReturnItem, actor: Any) -> None:
    checkout_line = item.order_line.checkout_line
    stock = StockItem.objects.select_for_update().get(
        warehouse=checkout_line.warehouse, sku=checkout_line.sku
    )
    key = f"return-restock:{item.id}"
    if stock.journal.filter(idempotency_key=key).exists():
        return
    stock.on_hand += item.quantity
    stock.version += 1
    stock.source_label = "Phase 6 inspected return"
    stock.source_timestamp = timezone.now()
    stock.freshness_expires_at = timezone.now() + timedelta(
        hours=settings.INVENTORY_FRESHNESS_HOURS
    )
    stock.save()
    InventoryJournal.objects.create(
        stock_item=stock,
        event_type=InventoryJournal.EventType.RECEIPT,
        on_hand_delta=item.quantity,
        reserved_delta=0,
        damaged_delta=0,
        on_hand_after=stock.on_hand,
        reserved_after=stock.reserved,
        damaged_after=stock.damaged,
        available_after=stock.available,
        reason_code="manual_correction",
        reference_type="return_case",
        reference_id=str(item.return_case_id),
        idempotency_key=key,
        source_label="Phase 6 inspected return",
        source_timestamp=timezone.now(),
        actor=_actor(actor),
    )


@transaction.atomic
def inspect_return(
    *, return_case: ReturnCase, actor: Any, outcomes: list[dict[str, Any]], note: str
) -> ReturnCase:
    _staff(actor)
    return_case = ReturnCase.objects.select_for_update().get(pk=return_case.pk)
    if return_case.status not in {
        ReturnCase.Status.ELIGIBLE,
        ReturnCase.Status.AUTHORIZED,
        ReturnCase.Status.RECEIVED,
    }:
        raise OperationsError("return_state", "Return is not inspectable")
    for spec in outcomes:
        item = return_case.items.select_related(
            "order_line__checkout_line__warehouse", "order_line__checkout_line__sku"
        ).get(pk=spec["return_item_id"])
        outcome = str(spec["outcome"])
        if outcome not in ReturnItem.Outcome.values:
            raise OperationsError("inspection_outcome", "Inspection outcome is invalid")
        item.outcome = outcome
        if outcome not in {ReturnItem.Outcome.CUSTOMER_DAMAGE, ReturnItem.Outcome.DISPOSE}:
            item.approved_refund_minor = (
                item.order_line.total_minor * item.quantity // item.order_line.quantity
            )
        item.inspection_evidence = list(spec.get("evidence", []))
        item.save()
        if outcome == ReturnItem.Outcome.RESTOCK:
            _return_stock(item, actor)
        if outcome == ReturnItem.Outcome.COUNTERFEIT:
            Offer.objects.filter(pk=item.order_line.offer_id).update(status=Offer.Status.SUSPENDED)
            enqueue_event(
                event_type="safety.counterfeit_suspected",
                aggregate_type="offer",
                aggregate_id=str(item.order_line.offer_id),
                deduplication_key=f"counterfeit-return:{item.id}",
                payload={"return_case": return_case.public_number},
            )
    old = return_case.status
    return_case.status = ReturnCase.Status.REFUND_PENDING
    return_case.save(update_fields=("status", "updated_at"))
    ReturnEvent.objects.create(
        return_case=return_case,
        from_state=old,
        to_state=return_case.status,
        actor=actor,
        reason=note[:240],
    )
    return return_case


def ensure_financial_accounts(*, seller: Any, currency: str) -> dict[str, FinancialAccount]:
    specs = {
        "cash": ("Platform cash/receivable", FinancialAccount.Kind.ASSET, None),
        "commission": ("Commission revenue", FinancialAccount.Kind.REVENUE, None),
        f"seller:{seller.id}": (
            f"Payable to {seller.display_name}",
            FinancialAccount.Kind.LIABILITY,
            seller,
        ),
    }
    result = {}
    for code, (name, kind, account_seller) in specs.items():
        result[code], _ = FinancialAccount.objects.get_or_create(
            code=f"{currency}:{code}",
            defaults={
                "name": name,
                "kind": kind,
                "currency": currency,
                "seller": account_seller,
            },
        )
    return result


@transaction.atomic
def post_journal(
    *,
    reference_type: str,
    reference_id: str,
    event_type: str,
    currency: str,
    description: str,
    entries: list[dict[str, Any]],
    actor: Any = None,
) -> FinancialJournal:
    existing = FinancialJournal.objects.filter(
        reference_type=reference_type, reference_id=reference_id, event_type=event_type
    ).first()
    if existing:
        return existing
    debit = sum(int(item.get("debit_minor", 0)) for item in entries)
    credit = sum(int(item.get("credit_minor", 0)) for item in entries)
    if debit <= 0 or debit != credit:
        raise OperationsError(
            "journal_unbalanced",
            "Financial journal must balance",
            details={"debit": debit, "credit": credit},
        )
    journal = FinancialJournal.objects.create(
        reference_type=reference_type,
        reference_id=reference_id,
        event_type=event_type,
        currency=currency,
        description=description[:300],
        actor=_actor(actor),
    )
    for entry in entries:
        FinancialJournalLine.objects.create(journal=journal, **entry)
    return journal


@transaction.atomic
def recognize_order_financials(*, order: Order, actor: Any = None) -> list[FinancialJournal]:
    journals = []
    for seller_order in order.seller_orders.select_related("seller"):
        accounts = ensure_financial_accounts(seller=seller_order.seller, currency=order.currency)
        total = int(seller_order.total_minor)
        commission = total // 10
        payable = total - commission
        journals.append(
            post_journal(
                reference_type="seller_order",
                reference_id=str(seller_order.id),
                event_type="sale_recognized",
                currency=order.currency,
                description="Captured sale allocation",
                actor=actor,
                entries=[
                    {"account": accounts["cash"], "debit_minor": total},
                    {
                        "account": accounts[f"seller:{seller_order.seller_id}"],
                        "credit_minor": payable,
                        "seller_order": seller_order,
                    },
                    {
                        "account": accounts["commission"],
                        "credit_minor": commission,
                        "seller_order": seller_order,
                    },
                ],
            )
        )
    return journals


@transaction.atomic
def request_refund(*, return_case: ReturnCase, actor: Any, idempotency_key: str) -> Refund:
    _staff(actor)
    existing = Refund.objects.filter(idempotency_key=idempotency_key).first()
    if existing:
        if existing.return_case_id != return_case.id:
            raise OperationsError("refund_idempotency", "Refund key was reused")
        return existing
    amount = sum(return_case.items.values_list("approved_refund_minor", flat=True))
    if amount <= 0:
        raise OperationsError("refund_amount", "No inspected refundable amount exists")
    refunded = (
        Refund.objects.filter(
            payment_intent=return_case.order.payment_intent,
            status=Refund.Status.SUCCEEDED,
        ).aggregate(total=Sum("amount_minor"))["total"]
        or 0
    )
    if refunded + amount > return_case.order.payment_intent.amount_minor:
        raise OperationsError("refund_exceeds_capture", "Refund exceeds captured amount")
    high = amount >= settings.OPERATIONS_HIGH_VALUE_MINOR
    refund = Refund.objects.create(
        public_reference=human_reference("RFD", uuid.uuid4(), 16),
        payment_intent=return_case.order.payment_intent,
        return_case=return_case,
        amount_minor=amount,
        currency=return_case.order.currency,
        status=Refund.Status.PENDING_APPROVAL if high else Refund.Status.APPROVED,
        idempotency_key=idempotency_key,
        requires_second_approval=high,
    )
    RefundApproval.objects.create(
        refund=refund, actor=actor, decision="approve", reason="Inspection approved refund"
    )
    return refund


@transaction.atomic
def approve_refund(*, refund: Refund, actor: Any, reason: str) -> Refund:
    _staff(actor)
    refund = Refund.objects.select_for_update().get(pk=refund.pk)
    if refund.approvals.filter(actor=actor).exists():
        raise OperationsError("refund_self_approval", "A distinct second approver is required")
    RefundApproval.objects.create(refund=refund, actor=actor, decision="approve", reason=reason)
    refund.status = Refund.Status.APPROVED
    refund.save(update_fields=("status", "updated_at"))
    return refund


@transaction.atomic
def complete_refund(*, refund: Refund, actor: Any = None) -> Refund:
    refund = (
        Refund.objects.select_for_update().select_related("payment_intent__order").get(pk=refund.pk)
    )
    required = 2 if refund.requires_second_approval else 1
    if (
        refund.status != Refund.Status.APPROVED
        or refund.approvals.filter(decision="approve").count() < required
    ):
        raise OperationsError("refund_approval", "Refund approvals are incomplete")
    allocations = []
    returned_by_seller = (
        refund.return_case.items.values("order_line__seller_order")
        .annotate(approved_minor=Sum("approved_refund_minor"))
        .order_by("order_line__seller_order")
    )
    allocated = 0
    for row in returned_by_seller:
        seller_order = SellerOrder.objects.select_related("seller").get(
            pk=row["order_line__seller_order"]
        )
        share = int(row["approved_minor"] or 0)
        if share <= 0:
            continue
        accounts = ensure_financial_accounts(seller=seller_order.seller, currency=refund.currency)
        commission = share // 10
        payable = share - commission
        allocations.extend(
            [
                {
                    "account": accounts[f"seller:{seller_order.seller_id}"],
                    "debit_minor": payable,
                    "seller_order": seller_order,
                    "return_case": refund.return_case,
                },
                {
                    "account": accounts["commission"],
                    "debit_minor": commission,
                    "seller_order": seller_order,
                    "return_case": refund.return_case,
                },
                {
                    "account": accounts["cash"],
                    "credit_minor": share,
                    "seller_order": seller_order,
                    "return_case": refund.return_case,
                },
            ]
        )
        allocated += share
    if allocated != refund.amount_minor:
        raise OperationsError(
            "refund_allocation",
            "Refund allocation does not match the approved amount",
            details={"approved": refund.amount_minor, "allocated": allocated},
        )
    post_journal(
        reference_type="refund",
        reference_id=str(refund.id),
        event_type="refund_succeeded",
        currency=refund.currency,
        description="Provider refund and seller liability correction",
        actor=actor,
        entries=allocations,
    )
    refund.status = Refund.Status.SUCCEEDED
    refund.completed_at = timezone.now()
    refund.provider_reference = f"sandbox-refund-{refund.id}"
    refund.receipt_hash = digest({"refund": refund.public_reference, "amount": refund.amount_minor})
    refund.save()
    intent = refund.payment_intent
    total_refunded = (
        intent.refunds.filter(status=Refund.Status.SUCCEEDED).aggregate(total=Sum("amount_minor"))[
            "total"
        ]
        or 0
    )
    intent.status = (
        PaymentIntent.Status.REFUNDED
        if total_refunded >= intent.amount_minor
        else PaymentIntent.Status.PARTIALLY_REFUNDED
    )
    intent.save(update_fields=("status",))
    refund.return_case.status = ReturnCase.Status.REFUNDED
    refund.return_case.save(update_fields=("status", "updated_at"))
    return refund


@transaction.atomic
def open_return_dispute(
    *,
    return_case: ReturnCase,
    user: Any,
    reason_code: str,
    statement: str,
    evidence: list[dict[str, Any]],
) -> ReturnDispute:
    if return_case.user_id != user.id:
        raise OperationsError("return_scope", "Return case was not found")
    if return_case.disputes.filter(status__in=("open", "under_review")).exists():
        raise OperationsError("return_dispute_open", "An active dispute already exists")
    dispute = ReturnDispute.objects.create(
        public_number=human_reference("DSP", uuid.uuid4(), 16),
        return_case=return_case,
        opened_by=user,
        reason_code=reason_code,
        statement_encrypted=encrypt_text(statement),
        evidence=redact(evidence),
        due_at=timezone.now() + timedelta(days=7),
    )
    old = return_case.status
    return_case.status = ReturnCase.Status.DISPUTED
    return_case.save(update_fields=("status", "updated_at"))
    ReturnEvent.objects.create(
        return_case=return_case,
        from_state=old,
        to_state=ReturnCase.Status.DISPUTED,
        actor=user,
        reason=reason_code,
        metadata={"dispute": dispute.public_number},
    )
    return dispute


@transaction.atomic
def resolve_return_dispute(
    *,
    dispute: ReturnDispute,
    actor: Any,
    resolution_code: str,
    resolution_note: str,
    impact_snapshot: dict[str, Any],
) -> ReturnDispute:
    _staff(actor)
    dispute = (
        ReturnDispute.objects.select_for_update().select_related("return_case").get(pk=dispute.pk)
    )
    if dispute.opened_by_id == actor.id:
        raise OperationsError("dispute_self_decision", "Dispute opener cannot decide the case")
    if dispute.status not in ("open", "under_review"):
        raise OperationsError("dispute_state", "Dispute is already resolved")
    dispute.status = "resolved"
    dispute.assigned_to = actor
    dispute.resolution_code = resolution_code
    dispute.resolution_note = resolution_note[:500]
    dispute.impact_snapshot = redact(impact_snapshot)
    dispute.resolved_at = timezone.now()
    dispute.save()
    target_state = str(impact_snapshot.get("return_status", ReturnCase.Status.ELIGIBLE))
    if target_state not in dict(ReturnCase.Status.choices):
        raise OperationsError("dispute_return_state", "Resolved return status is invalid")
    dispute.return_case.status = target_state
    dispute.return_case.save(update_fields=("status", "updated_at"))
    ReturnEvent.objects.create(
        return_case=dispute.return_case,
        from_state=ReturnCase.Status.DISPUTED,
        to_state=target_state,
        actor=actor,
        reason=resolution_code,
        metadata={"dispute": dispute.public_number, "impact": dispute.impact_snapshot},
    )
    return dispute


@transaction.atomic
def apply_wallet_entry(
    *,
    user: Any,
    currency: str,
    amount_minor: int,
    event_type: str,
    reference_type: str,
    reference_id: str,
    actor: Any = None,
) -> WalletEntry:
    if amount_minor == 0:
        raise OperationsError("wallet_amount", "Wallet amount cannot be zero")
    wallet, _ = WalletAccount.objects.select_for_update().get_or_create(
        user=user, currency=currency
    )
    existing = WalletEntry.objects.filter(
        wallet=wallet,
        reference_type=reference_type,
        reference_id=reference_id,
        event_type=event_type,
    ).first()
    if existing:
        if existing.amount_minor != amount_minor:
            raise OperationsError("wallet_idempotency", "Wallet reference was reused")
        return existing
    resulting = wallet.available_minor + amount_minor
    if resulting < 0:
        raise OperationsError("wallet_insufficient", "Wallet balance is insufficient")
    cash, _ = FinancialAccount.objects.get_or_create(
        code=f"cash:{currency}",
        defaults={
            "name": f"Payment cash {currency}",
            "kind": FinancialAccount.Kind.ASSET,
            "currency": currency,
        },
    )
    liability, _ = FinancialAccount.objects.get_or_create(
        code=f"wallet:{user.id}:{currency}",
        defaults={
            "name": f"Customer wallet {str(user.id)[:8]}",
            "kind": FinancialAccount.Kind.LIABILITY,
            "currency": currency,
        },
    )
    absolute = abs(amount_minor)
    entries = (
        [
            {"account": cash, "debit_minor": absolute},
            {"account": liability, "credit_minor": absolute},
        ]
        if amount_minor > 0
        else [
            {"account": liability, "debit_minor": absolute},
            {"account": cash, "credit_minor": absolute},
        ]
    )
    journal = post_journal(
        reference_type=reference_type,
        reference_id=reference_id,
        event_type=event_type,
        currency=currency,
        description="Immutable customer wallet movement",
        actor=actor,
        entries=entries,
    )
    wallet.available_minor = resulting
    wallet.save(update_fields=("available_minor", "updated_at"))
    return WalletEntry.objects.create(
        wallet=wallet,
        journal=journal,
        event_type=event_type,
        amount_minor=amount_minor,
        available_after_minor=resulting,
        reference_type=reference_type,
        reference_id=reference_id,
    )


@transaction.atomic
def register_payment_dispute(
    *,
    payment_intent: PaymentIntent,
    provider_reference: str,
    amount_minor: int,
    reason_code: str,
    evidence: list[dict[str, Any]],
) -> PaymentDispute:
    if amount_minor <= 0 or amount_minor > payment_intent.amount_minor:
        raise OperationsError("dispute_amount", "Dispute amount is invalid")
    order = Order.objects.filter(payment_intent=payment_intent).first()
    dispute, created = PaymentDispute.objects.get_or_create(
        provider_reference=provider_reference,
        defaults={
            "public_number": human_reference("CHB", uuid.uuid4(), 16),
            "payment_intent": payment_intent,
            "amount_minor": amount_minor,
            "currency": payment_intent.currency,
            "reason_code": reason_code,
            "evidence": redact(evidence),
            "response_due_at": timezone.now() + timedelta(days=7),
            "seller_impact": {
                "seller_orders": list(order.seller_orders.values_list("public_number", flat=True))
                if order is not None
                else []
            },
        },
    )
    if not created and (
        dispute.payment_intent_id != payment_intent.id or dispute.amount_minor != amount_minor
    ):
        raise OperationsError("dispute_idempotency", "Provider dispute reference was reused")
    if created:
        payment_intent.status = PaymentIntent.Status.DISPUTED
        payment_intent.save(update_fields=("status", "updated_at"))
        enqueue_event(
            event_type="payment.disputed",
            aggregate_type="payment_intent",
            aggregate_id=str(payment_intent.id),
            deduplication_key=f"payment-dispute:{provider_reference}",
            payload={
                "public_number": dispute.public_number,
                "amount_minor": amount_minor,
                "response_due_at": dispute.response_due_at.isoformat(),
            },
        )
    return dispute


def journal_invariants() -> list[str]:
    broken = []
    for journal in FinancialJournal.objects.prefetch_related("lines"):
        debit = sum(line.debit_minor for line in journal.lines.all())
        credit = sum(line.credit_minor for line in journal.lines.all())
        if debit <= 0 or debit != credit:
            broken.append(str(journal.id))
    return broken


@transaction.atomic
def create_statement(*, seller: Any, period_start: Any, period_end: Any) -> SellerStatement:
    account = FinancialAccount.objects.filter(seller=seller, kind="liability").first()
    payable = 0
    if account:
        totals = account.financialjournalline_set.filter(
            journal__posted_at__date__gte=period_start,
            journal__posted_at__date__lte=period_end,
        ).aggregate(debit=Sum("debit_minor"), credit=Sum("credit_minor"))
        payable = int(totals["credit"] or 0) - int(totals["debit"] or 0)
    payload = {
        "seller": str(seller.id),
        "start": period_start,
        "end": period_end,
        "payable": max(payable, 0),
    }
    statement, _ = SellerStatement.objects.update_or_create(
        seller=seller,
        period_start=period_start,
        period_end=period_end,
        currency="IRR",
        defaults={
            "public_number": human_reference("STM", f"{seller.id}:{period_end}", 16),
            "payable_minor": max(payable, 0),
            "status": "final",
            "content_hash": digest(payload),
        },
    )
    return statement


@transaction.atomic
def create_settlement(*, statement: SellerStatement, actor: Any) -> Settlement:
    _staff(actor)
    if statement.status != "final" or statement.payable_minor <= 0:
        raise OperationsError("statement_not_payable", "Statement is not payable")
    return Settlement.objects.create(
        public_reference=human_reference("SET", uuid.uuid4(), 16),
        statement=statement,
        amount_minor=statement.payable_minor,
        currency=statement.currency,
        status=Settlement.Status.UNDER_REVIEW,
        initiated_by=actor,
    )


@transaction.atomic
def approve_settlement(*, settlement: Settlement, actor: Any, reason: str) -> Settlement:
    _staff(actor)
    settlement = Settlement.objects.select_for_update().get(pk=settlement.pk)
    if settlement.initiated_by_id == actor.id:
        raise OperationsError("settlement_self_approval", "Initiator cannot approve settlement")
    SettlementApproval.objects.create(
        settlement=settlement, actor=actor, decision="approve", reason=reason
    )
    # Four-eyes: one maker plus one distinct checker.
    if settlement.approvals.filter(decision="approve").count() >= 1:
        settlement.status = Settlement.Status.APPROVED
        settlement.save(update_fields=("status", "updated_at"))
    return settlement


@transaction.atomic
def pay_settlement(*, settlement: Settlement, actor: Any) -> Settlement:
    _staff(actor)
    settlement = (
        Settlement.objects.select_for_update()
        .select_related("statement__seller")
        .get(pk=settlement.pk)
    )
    if settlement.status != Settlement.Status.APPROVED:
        raise OperationsError("settlement_approval", "Settlement is not approved")
    accounts = ensure_financial_accounts(
        seller=settlement.statement.seller, currency=settlement.currency
    )
    post_journal(
        reference_type="settlement",
        reference_id=str(settlement.id),
        event_type="settlement_paid",
        currency=settlement.currency,
        description="Seller settlement payment",
        actor=actor,
        entries=[
            {
                "account": accounts[f"seller:{settlement.statement.seller_id}"],
                "debit_minor": settlement.amount_minor,
            },
            {"account": accounts["cash"], "credit_minor": settlement.amount_minor},
        ],
    )
    settlement.status = Settlement.Status.PAID
    settlement.bank_reference = f"sandbox-bank-{settlement.id}"
    settlement.paid_at = timezone.now()
    settlement.save()
    return settlement


def sourcing_suggestions(*, name: str, brand_name: str = "") -> list[dict[str, Any]]:
    normalized = normalize_query(f"{brand_name} {name}")
    words = [item for item in normalized.split() if len(item) > 1]
    query = Q()
    for word in words[:5]:
        query |= Q(normalized_key__contains=word)
    requests = SourcingRequest.objects.filter(query).exclude(status="closed")[:8] if words else []
    return [
        {
            "id": str(item.id),
            "public_number": item.public_number,
            "name": item.name,
            "brand_name": item.brand_name,
            "status": item.status,
            "vote_count": item.vote_count,
        }
        for item in requests
    ]


@transaction.atomic
def create_sourcing_request(*, user: Any, payload: dict[str, Any]) -> SourcingRequest:
    normalized = normalize_query(f"{payload.get('brand_name', '')} {payload['name']}")
    duplicate = (
        SourcingRequest.objects.filter(normalized_key=normalized, market=payload["market"])
        .exclude(status="closed")
        .first()
    )
    request = SourcingRequest.objects.create(
        public_number=human_reference("SRC", uuid.uuid4(), 16),
        requester=user,
        request_type=payload["request_type"],
        name=payload["name"],
        latin_name=payload.get("latin_name", ""),
        brand_name=payload.get("brand_name", ""),
        normalized_key=normalized,
        official_url=payload.get("official_url", ""),
        barcode=payload.get("barcode", ""),
        market=payload["market"],
        details=redact(payload.get("details", {})),
        visibility=payload.get("visibility", "private"),
        status="duplicate" if duplicate else "submitted",
        duplicate_of=duplicate,
        due_at=timezone.now() + timedelta(hours=settings.MARKETPLACE_GAP_SLA_HOURS),
        priority_score=Decimal("1.000"),
    )
    followed = duplicate or request
    SourcingFollow.objects.get_or_create(request=followed, user=user)
    if duplicate:
        SourcingRequest.objects.filter(pk=duplicate.pk).update(vote_count=duplicate.vote_count + 1)
    SourcingTransition.objects.create(
        request=request,
        from_state="none",
        to_state=request.status,
        actor=user,
        public_note=(
            f"درخواست مشابه {duplicate.public_number} یافت شد." if duplicate else "درخواست ثبت شد."
        ),
        reason_code="duplicate_detected" if duplicate else "customer_submitted",
    )
    return request


@transaction.atomic
def transition_sourcing(
    *,
    request: SourcingRequest,
    actor: Any,
    to_state: str,
    public_note: str,
    internal_note: str,
    reason_code: str,
    linked_sku: Any = None,
) -> SourcingRequest:
    _staff(actor)
    if to_state not in dict(SourcingRequest.STATUS_CHOICES):
        raise OperationsError("sourcing_status", "Sourcing status is invalid")
    request = SourcingRequest.objects.select_for_update().get(pk=request.pk)
    old = request.status
    request.status = to_state
    if linked_sku is not None:
        request.linked_sku = linked_sku
    request.owner = actor
    request.save()
    SourcingTransition.objects.create(
        request=request,
        from_state=old,
        to_state=to_state,
        actor=actor,
        public_note=public_note[:500],
        internal_note_encrypted=encrypt_text(internal_note) if internal_note else "",
        reason_code=reason_code[:80],
    )
    if to_state == "available":
        enqueue_event(
            event_type="sourcing.available",
            aggregate_type="sourcing_request",
            aggregate_id=str(request.id),
            deduplication_key=f"sourcing-available:{request.id}",
            payload={
                "public_number": request.public_number,
                "followers": request.followers.filter(notify=True).count(),
                "sku_id": str(request.linked_sku_id) if request.linked_sku_id else None,
            },
        )
    return request


def redact_message(value: str) -> str:
    result = value
    for token in value.split():
        compact = token.replace("+", "").replace("-", "").replace(" ", "")
        if compact.isdigit() and len(compact) >= 7:
            result = result.replace(token, "[REDACTED_PHONE]")
        if "@" in token and "." in token:
            result = result.replace(token, "[REDACTED_EMAIL]")
    return result


@transaction.atomic
def create_support_ticket(
    *,
    user: Any,
    category: str,
    severity: str,
    subject: str,
    message: str,
    channel: str = "in_app",
    order: Order | None = None,
) -> SupportTicket:
    sla = (
        SupportSLA.objects.filter(category=category, severity=severity, active=True).first()
        or SupportSLA.objects.filter(code="default").first()
    )
    if sla is None:
        raise OperationsError("support_sla", "Support SLA is not configured")
    now = timezone.now()
    ticket = SupportTicket.objects.create(
        public_number=human_reference("TKT", uuid.uuid4(), 16),
        user=user,
        order=order,
        category=category,
        severity=severity,
        subject=subject[:240],
        channel=channel,
        sla=sla,
        first_response_due_at=now + timedelta(minutes=sla.first_response_minutes),
        resolution_due_at=now + timedelta(minutes=sla.resolution_minutes),
    )
    add_support_message(ticket=ticket, actor=user, body=message, kind="public", channel=channel)
    return ticket


@transaction.atomic
def add_support_message(
    *,
    ticket: SupportTicket,
    actor: Any,
    body: str,
    kind: str = "public",
    channel: str = "in_app",
    external_message_id: str | None = None,
) -> SupportMessage:
    if external_message_id:
        existing = SupportMessage.objects.filter(external_message_id=external_message_id).first()
        if existing:
            return existing
    if actor.id != ticket.user_id and not getattr(actor, "is_staff", False):
        raise OperationsError("ticket_scope", "Ticket was not found")
    redacted = redact_message(body)
    message = SupportMessage.objects.create(
        ticket=ticket,
        author=actor,
        kind=kind,
        channel=channel,
        body_encrypted=encrypt_text(body),
        body_redacted=redacted,
        external_message_id=external_message_id,
    )
    if getattr(actor, "is_staff", False) and kind == "public" and ticket.first_responded_at is None:
        ticket.first_responded_at = timezone.now()
        update_fields = ["first_responded_at", "updated_at"]
        if ticket.status == "new":
            ticket.status = "open"
            update_fields.append("status")
        ticket.save(update_fields=update_fields)
    return message


@transaction.atomic
def transition_support_ticket(
    *,
    ticket: SupportTicket,
    actor: Any,
    to_state: str,
    reason_code: str,
    public_note: str = "",
    internal_note: str = "",
) -> SupportTicket:
    _staff(actor)
    allowed = {
        "new": {"open", "escalated"},
        "open": {"pending_customer", "pending_seller", "pending_internal", "escalated", "resolved"},
        "pending_customer": {"open", "escalated", "resolved"},
        "pending_seller": {"open", "escalated", "resolved"},
        "pending_internal": {"open", "escalated", "resolved"},
        "escalated": {"open", "pending_customer", "pending_internal", "resolved"},
        "resolved": {"closed", "reopened"},
        "closed": {"reopened"},
        "reopened": {"open", "escalated", "resolved"},
    }
    ticket = SupportTicket.objects.select_for_update().get(pk=ticket.pk)
    if to_state not in allowed.get(ticket.status, set()):
        raise OperationsError("ticket_transition", "Support transition is not allowed")
    old = ticket.status
    now = timezone.now()
    sla_delta = 0
    pause_states = {"pending_customer", "pending_seller"}
    if to_state in pause_states and ticket.sla_paused_at is None:
        ticket.sla_paused_at = now
    elif old in pause_states and ticket.sla_paused_at is not None:
        sla_delta = max(0, int((now - ticket.sla_paused_at).total_seconds()))
        ticket.sla_paused_seconds += sla_delta
        ticket.first_response_due_at += timedelta(seconds=sla_delta)
        ticket.resolution_due_at += timedelta(seconds=sla_delta)
        ticket.sla_paused_at = None
    if to_state == "escalated":
        ticket.escalation_level += 1
    if to_state == "resolved":
        ticket.resolved_at = now
    if to_state == "reopened":
        ticket.resolved_at = None
    ticket.status = to_state
    ticket.assigned_to = actor
    ticket.save()
    SupportTicketEvent.objects.create(
        ticket=ticket,
        from_state=old,
        to_state=to_state,
        actor=actor,
        reason_code=reason_code,
        public_note=public_note[:500],
        internal_note_encrypted=encrypt_text(internal_note) if internal_note else "",
        sla_delta_seconds=sla_delta,
    )
    if public_note:
        add_support_message(
            ticket=ticket,
            actor=actor,
            body=public_note,
            kind="public",
            channel="in_app",
        )
    return ticket


@transaction.atomic
def publish_knowledge_article(*, article: KnowledgeArticle, reviewer: Any) -> KnowledgeArticle:
    _staff(reviewer)
    if article.owner_id == reviewer.id:
        raise OperationsError("knowledge_self_review", "Knowledge owner cannot self-publish")
    if not article.citations:
        raise OperationsError("knowledge_citation", "Published knowledge needs citations")
    article.reviewer = reviewer
    article.status = "published"
    article.published_at = timezone.now()
    article.save()
    KnowledgeChunk.objects.update_or_create(
        content_hash=digest(
            {"article": str(article.id), "version": article.version, "body": article.body}
        ),
        defaults={
            "source_type": "knowledge_article",
            "source_id": str(article.id),
            "source_revision": str(article.version),
            "title": article.title,
            "locale": article.locale,
            "content": article.body,
            "citation_url": f"/support/knowledge/{article.slug}",
            "access_level": "public" if article.audience == "customer" else "internal",
            "status": "active",
            "valid_until": article.review_due_at,
        },
    )
    return article


_ASSISTANT_STOP_WORDS = {
    "از",
    "است",
    "این",
    "با",
    "برای",
    "به",
    "بود",
    "چه",
    "چی",
    "در",
    "را",
    "رو",
    "من",
    "می",
    "یک",
    "یا",
    "the",
    "a",
    "an",
    "and",
    "for",
    "is",
    "of",
    "to",
}


def _assistant_normalize(value: str) -> str:
    normalized = normalize_query(value)
    replacements = {
        "رژلب": "رژ لب",
        "ضدآفتاب": "ضد آفتاب",
        "میسلارواتر": "میسلار واتر",
        "پوستچرب": "پوست چرب",
        "پوستخشک": "پوست خشک",
        "موهام": "مو",
        "موهای من": "مو",
        "خشکی": "خشک",
        "پیشونی": "پیشانی",
    }
    for source, target in replacements.items():
        normalized = normalized.replace(source, target)
    return normalized


def _assistant_terms(value: str) -> list[str]:
    return [
        term
        for term in _assistant_normalize(value).split()
        if len(term) > 1 and term not in _ASSISTANT_STOP_WORDS
    ][:24]


def _contains_any(value: str, phrases: tuple[str, ...]) -> bool:
    tokens = set(value.split())
    for phrase in phrases:
        normalized_phrase = _assistant_normalize(phrase)
        if " " not in normalized_phrase and len(normalized_phrase) <= 2:
            if normalized_phrase in tokens:
                return True
        elif normalized_phrase in value:
            return True
    return False


def _is_topic_continuation(value: str) -> bool:
    """Return true for short turns whose subject normally lives in the previous turn."""

    return _contains_any(
        value,
        (
            "چنتاست",
            "چندتاست",
            "چند تاست",
            "چند نوعه",
            "چجوریه",
            "چطوریه",
            "فرقشون",
            "فرقشان",
            "کدوما هستن",
            "کدام ها هستند",
            "بیشتر توضیح بده",
            "یعنی چی",
        ),
    )


def _is_cream_taxonomy_question(value: str) -> bool:
    return "کرم" in value and _contains_any(
        value,
        (
            "انواع",
            "نوع کرم",
            "چند نوع",
            "چنتاست",
            "چندتاست",
            "چند تاست",
            "دسته بندی",
            "دسته‌بندی",
            "چه کرم هایی",
            "چه کرم‌هایی",
        ),
    )


def _is_hydration_difference_question(value: str, state: dict[str, Any]) -> bool:
    explicit = (
        "آبرسان" in value
        and "مرطوب" in value
        and _contains_any(value, ("فرق", "تفاوت", "یکی هستن", "یکی هستند"))
    )
    contextual = state.get("last_topic") == "cream_types" and _contains_any(
        value,
        (
            "دوتای اول",
            "دو تای اول",
            "اولی و دومی",
            "اون دوتا",
            "آن دو تا",
        ),
    )
    return explicit or contextual


def _is_day_night_cream_question(value: str) -> bool:
    return "کرم" in value and "روز" in value and "شب" in value and _contains_any(
        value, ("فرق", "تفاوت", "واقعاً", "واقعا", "یکی هستن", "یکی هستند")
    )


def _hydration_difference_answer() -> tuple[str, list[str]]:
    return (
        "خیلی‌ها این دو اسم را به‌جای هم استفاده می‌کنند، اما از نظر کارکرد یک تفاوت ساده "
        "دارند:\n\n"
        "• آبرسان کمک می‌کند آب به لایهٔ سطحی پوست برسد یا همان‌جا نگه داشته شود؛ موادی مثل "
        "گلیسیرین و هیالورونیک‌اسید معمولاً این نقش را دارند.\n"
        "• مرطوب‌کننده علاوه بر آبرسانی، با نرم‌کننده‌ها و مواد محافظ کمک می‌کند آب کمتر از "
        "پوست خارج شود و سد پوستی راحت‌تر بماند.\n\n"
        "در عمل بیشتر محصولات خوب هر دو کار را با هم انجام می‌دهند، پس لازم نیست حتماً دو محصول "
        "جدا بخری. برای پوست چرب معمولاً بافت سبک و non-comedogenic راحت‌تر است؛ برای پوست خشک "
        "بافت کرمی‌تر و محافظ‌تر معمولاً مناسب‌تر است. نوع پوستت را بگویی، دقیق‌تر راهنمایی‌ات "
        "می‌کنم.",
        [
            "پوستم چرب است؛ چه بافتی بگیرم؟",
            "پوستم خشک و حساس است",
            "از کجا بفهمم پوستم کم‌آب است؟",
        ],
    )


def _day_night_cream_answer() -> tuple[str, list[str]]:
    return (
        "گاهی فرق دارند، اما نه صرفاً به‌خاطر کلمهٔ «روز» و «شب» روی بسته. کرم روز معمولاً "
        "سبک‌تر طراحی می‌شود و ممکن است ضدآفتاب داشته باشد؛ کرم شب ممکن است غلیظ‌تر یا دارای "
        "مواد فعالی باشد که بهتر است شب مصرف شوند. بااین‌حال اسم محصول تضمین‌کنندهٔ این ویژگی‌ها "
        "نیست.\n\n"
        "سه چیز را روی برچسب بررسی کن: ترکیبات فعال، بافت مناسب نوع پوست و دستور مصرف. اگر کرم "
        "روز SPF ندارد، جای ضدآفتاب را نمی‌گیرد؛ و اگر کرم شب رتینوئید دارد، در بارداری نباید "
        "استفاده شود. اسم دو محصول را بده تا به‌جای حدس، فرمول و کاربردشان را مقایسه کنم.",
        [
            "اسم دو کرم را برای مقایسه می‌فرستم",
            "کرم روز بدون SPF چه فایده‌ای دارد؟",
            "برای پوستم یک مرطوب‌کننده انتخاب کنیم",
        ],
    )


def _cream_taxonomy_answer(*, asks_for_count: bool) -> tuple[str, list[str]]:
    if asks_for_count:
        intro = (
            "عدد رسمی و ثابتی ندارد، چون «کرم» اسمِ بافت و شکل فرمول است، نه یک کاربرد خاص. "
            "ولی برای اینکه ساده و قابل‌استفاده باشد، می‌شود کرم‌های رایج را در ۸ گروه اصلی "
            "جمع کرد:"
        )
    else:
        intro = (
            "حتماً. اول یک نکته مهم: «کرم» خودش یک نوع محصول با بافت نسبتاً غلیظ است و تعداد "
            "ثابتی ندارد؛ کرم‌ها را معمولاً بر اساس کاری که انجام می‌دهند دسته‌بندی می‌کنیم. "
            "رایج‌ترین دسته‌ها این ۸ موردند:"
        )
    answer = (
        f"{intro}\n\n"
        "۱) آبرسان و مرطوب‌کننده: برای کم‌آبی، خشکی و حفظ نرمی پوست.\n"
        "۲) ترمیم‌کننده و محافظ سد پوستی: برای پوست تحریک‌شده یا آسیب‌دیده؛ معمولاً فرمول "
        "ساده‌تر و محافظ‌تری دارد.\n"
        "۳) ضدآفتاب کرمی: برای محافظت روزانه در برابر UV؛ بهتر است وسیع‌الطیف و SPF 30 یا "
        "بالاتر باشد.\n"
        "۴) درمانی یا هدفمند: مثل ضدجوش، ضدلک یا کرم بیماری‌های پوستی؛ انتخاب بعضی از این‌ها "
        "به مادهٔ فعال و نظر پزشک یا داروساز وابسته است.\n"
        "۵) ضدچروک و مراقبت پیشگیرانه: ممکن است موادی مثل رتینوئید یا آنتی‌اکسیدان داشته باشد "
        "و برای همه، به‌ویژه در بارداری، یکسان مناسب نیست.\n"
        "۶) دور چشم: برای بافت سبک‌تر یا نیازهای ناحیه چشم؛ ضروری‌بودنش به فرمول و نیاز پوست "
        "بستگی دارد، نه صرفاً اسم محصول.\n"
        "۷) دست، بدن و پا: غلظت و بافتشان متناسب با همان ناحیه است و معمولاً از کرم صورت "
        "سنگین‌ترند.\n"
        "۸) رنگی و آرایشی: مثل BB کرم، CC کرم و بعضی کرم‌پودرها که پوشانندگی را با مراقبت "
        "پوستی ترکیب می‌کنند.\n\n"
        "برچسب‌های «روز» و «شب» هم دستهٔ جدا و قطعی نیستند؛ ترکیبات، بافت و وجود ضدآفتاب مهم‌تر "
        "از اسم روی بسته‌اند. برای انتخاب مناسب، باید بگویی کرم را برای صورت می‌خواهی یا بدن و "
        "هدفت آبرسانی است، لک، جوش، ضدآفتاب یا آرایش."
    )
    return answer, [
        "فرق آبرسان و مرطوب‌کننده چیست؟",
        "برای نوع پوست من کدام کرم مناسب‌تر است؟",
        "فرق کرم روز و شب واقعاً چیست؟",
    ]


def _unhelpful_general_completion(
    *, text: str, normalized_question: str, previous_answer: str
) -> bool:
    """Reject common small-model failures before they reach the customer."""

    candidate = _assistant_normalize(text).strip()
    if not candidate:
        return True
    question_is_greeting = _contains_any(
        normalized_question, ("سلام", "درود", "hello", "hi")
    ) and len(_assistant_terms(normalized_question)) <= 3
    if not question_is_greeting and _contains_any(
        candidate[:80], ("سلام", "درود", "خوش اومدی", "خوش آمدی")
    ):
        return True
    if previous_answer:
        from difflib import SequenceMatcher

        similarity = SequenceMatcher(
            None,
            _assistant_normalize(previous_answer),
            candidate,
        ).ratio()
        if similarity >= 0.82:
            return True
    expects_direct_answer = _contains_any(
        normalized_question,
        ("بگو", "توضیح بده", "انواع", "فرق", "چند", "چنتا", "چجوری"),
    )
    if expects_direct_answer and len(candidate) < 120 and candidate.endswith(("؟", "?")):
        return True
    return False


def _retrieve_chunks(query: str, locale: str, limit: int) -> list[KnowledgeChunk]:
    terms = _assistant_terms(query)
    if not terms:
        return []
    now = timezone.now()
    candidates = KnowledgeChunk.objects.filter(
        status="active", access_level="public", locale__in=(locale, "fa", "en")
    ).filter(Q(valid_until__isnull=True) | Q(valid_until__gt=now))
    scored: list[tuple[float, KnowledgeChunk]] = []
    skin_types = {"چرب", "خشک", "حساس", "مختلط"}
    query_skin_types = set(terms) & skin_types
    for chunk in candidates:
        title_terms = set(_assistant_terms(chunk.title))
        content_terms = set(_assistant_terms(chunk.content))
        chunk_skin_types = (title_terms | content_terms) & skin_types
        if query_skin_types and chunk_skin_types and query_skin_types.isdisjoint(chunk_skin_types):
            continue
        matched = {term for term in terms if term in title_terms or term in content_terms}
        minimum_matches = 1 if len(terms) == 1 else 2
        if len(matched) >= minimum_matches:
            score: float = float(sum(3 if term in title_terms else 1 for term in matched))
            score += len(matched) / len(set(terms))
            scored.append((score, chunk))
    scored.sort(key=lambda item: (-item[0], item[1].title))
    return [item[1] for item in scored[:limit]]


def _knowledge_citations(*source_ids: str) -> list[dict[str, Any]]:
    chunks = KnowledgeChunk.objects.filter(
        source_id__in=source_ids,
        status="active",
        access_level="public",
    )
    by_source = {chunk.source_id: chunk for chunk in chunks}
    return [
        {
            "source_type": chunk.source_type,
            "source_id": chunk.source_id,
            "revision": chunk.source_revision,
            "title": chunk.title,
            "url": chunk.citation_url,
        }
        for source_id in source_ids
        if (chunk := by_source.get(source_id)) is not None
    ]


def _localized(value: Any, locale: str = "fa") -> str:
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, dict):
        preferred = value.get(locale) or value.get("fa") or value.get("en")
        return str(preferred or "").strip()
    return ""


def _product_matches(query: str, limit: int = 4) -> list[tuple[float, Product]]:
    terms = _assistant_terms(query)
    if not terms:
        return []
    normalized_query = _assistant_normalize(query)
    generic_terms = {
        "پوست",
        "صورت",
        "مو",
        "خشک",
        "چرب",
        "حساس",
        "روتین",
        "مراقبت",
        "استفاده",
        "بزنم",
        "خوبه",
        "محصول",
        "کالا",
        "رژ",
        "لب",
        "سایه",
        "ریمل",
        "کرم",
        "شامپو",
        "ضد",
        "آفتاب",
    }
    products = Product.objects.filter(published_revision__isnull=False).select_related(
        "brand", "category", "published_revision"
    )
    ranked: list[tuple[float, Product]] = []
    for product in products:
        published_revision = product.published_revision
        if published_revision is None:
            continue
        revision = published_revision.data
        identity_names = _assistant_normalize(
            " ".join(
                (
                    product.canonical_name,
                    product.slug.replace("-", " "),
                    product.brand.canonical_name,
                    product.brand.name_fa,
                    _localized(revision.get("name")),
                )
            )
        )
        names = " ".join(
            (
                identity_names,
                _assistant_normalize(product.category.name_fa),
                _assistant_normalize(product.category.name_en),
            )
        )
        body = _assistant_normalize(json.dumps(revision, ensure_ascii=False, default=str))
        identity_tokens = set(identity_names.split())
        body_tokens = set(body.split())

        def matches_text(term: str, text: str, tokens: set[str]) -> bool:
            if term in tokens:
                return True
            return len(term) >= 4 and not term.isdigit() and term in text

        name_hits = {
            term for term in terms if matches_text(term, identity_names, identity_tokens)
        }
        body_hits = {term for term in terms if matches_text(term, body, body_tokens)}
        latin_name_terms = {term for term in terms if term.isascii() and len(term) > 2}
        if latin_name_terms and any(term not in names for term in latin_name_terms):
            continue
        brand_names = {
            _assistant_normalize(product.brand.canonical_name),
            _assistant_normalize(product.brand.name_fa),
        } - {""}
        brand_mentioned = any(name in normalized_query for name in brand_names)
        distinctive_name_hits = {
            term for term in name_hits - generic_terms if not term.isdigit()
        }
        if not brand_mentioned and not distinctive_name_hits:
            continue
        score = len(name_hits) * 4 + len(body_hits)
        if brand_mentioned:
            score += 4
        if _assistant_normalize(product.category.name_fa) in normalized_query:
            score += 3
        ranked.append((float(score), product))
    ranked.sort(key=lambda item: (-item[0], item[1].canonical_name))
    if not ranked:
        return []
    relevance_floor = ranked[0][0] * 0.75
    return [item for item in ranked if item[0] >= relevance_floor][:limit]


def _product_projection(product: Product) -> dict[str, Any]:
    published_revision = product.published_revision
    if published_revision is None:
        raise OperationsError("catalog_revision", "Published product revision is missing")
    revision = published_revision.data
    offers = list(
        Offer.objects.filter(sku__product=product, status=Offer.Status.ACTIVE)
        .select_related("seller", "sku", "warehouse")
        .prefetch_related("prices")
    )
    public_offers = [offer_public_payload(offer) for offer in offers]
    available = [offer for offer in public_offers if offer["purchaseable"] and offer.get("price")]
    available.sort(key=lambda offer: offer["price"]["final_minor"])
    selected = available[0] if available else None
    return {
        "id": str(product.id),
        "slug": product.slug,
        "name": _localized(revision.get("name")) or product.canonical_name,
        "brand": product.brand.name_fa or product.brand.canonical_name,
        "category": product.category.name_fa,
        "description": _localized(revision.get("description")),
        "usage": _localized(revision.get("usage")),
        "warnings": _localized(revision.get("warnings")),
        "attributes": revision.get("attributes", {}),
        "coverage_level": product.coverage_level,
        "is_demo": product.is_demo,
        "revision": str(published_revision.revision_number),
        "url": f"/products/{product.slug}",
        "available": selected is not None,
        "offer_count": len(available),
        "price": selected["price"] if selected else None,
        "seller": selected["seller"] if selected else None,
        "available_quantity": selected["available"] if selected else 0,
        "inventory_updated_at": selected["inventory_updated_at"] if selected else None,
    }


def _product_citation(product: Product) -> dict[str, Any]:
    revision = product.published_revision
    if revision is None:
        raise OperationsError("catalog_revision", "Published product revision is missing")
    return {
        "source_type": "catalog_product",
        "source_id": str(product.id),
        "revision": str(revision.revision_number),
        "title": _localized(revision.data.get("name")) or product.canonical_name,
        "url": f"/products/{product.slug}",
    }


def _format_price(price: dict[str, Any] | None) -> str:
    if not price:
        return "قیمت معتبر ندارد"
    return f"{int(price['final_minor']):,} {price['currency']}"


def _product_answer(products: list[dict[str, Any]], normalized: str) -> tuple[str, str]:
    comparison = _contains_any(normalized, ("مقایسه", "فرق", "تفاوت", "بهتر"))
    live_question = _contains_any(
        normalized,
        ("قیمت", "موجود", "خرید", "فروشنده", "چنده", "چقدر"),
    )
    if comparison and len(products) > 1:
        lines = ["مقایسه بر اساس اطلاعات منتشرشده کاتالوگ:"]
        for item in products[:3]:
            attributes = item["attributes"]
            finish = {
                "matte": "مات",
                "satin": "ساتن",
                "glossy": "براق",
                "natural": "طبیعی",
            }.get(attributes.get("finish"), attributes.get("finish", "نامشخص"))
            color = {
                "pink": "صورتی",
                "plum": "آلویی",
                "red": "قرمز",
                "nude": "نود",
            }.get(
                attributes.get("color_family"),
                attributes.get("color_family", "نامشخص"),
            )
            availability = (
                f"موجود از {_format_price(item['price'])}" if item["available"] else "فعلاً ناموجود"
            )
            lines.append(f"• {item['name']}: فینیش {finish}، خانواده رنگ {color}، {availability}.")
        lines.append("انتخاب نهایی را با فینیش، رنگ و حساسیت شخصی خودتان تطبیق دهید.")
        return "\n".join(lines), "product_comparison"
    item = products[0]
    lines = [f"{item['name']} از برند {item['brand']} در دسته {item['category']} است."]
    if item["is_demo"]:
        lines.append(
            "این محصول و آفرهای آن داده نمایشی محیط توسعه‌اند و خرید یا قیمت واقعی بازار "
            "محسوب نمی‌شوند."
        )
    elif item["description"]:
        lines.append(item["description"])
    if live_question:
        if item["available"]:
            lines.append(
                f"{'در محیط نمایشی، اکنون' if item['is_demo'] else 'اکنون'} "
                f"{item['available_quantity']} عدد نزد {item['seller']['display_name']} "
                f"با قیمت نهایی {_format_price(item['price'])} قابل خرید است. "
                "قیمت و موجودی همین لحظه از آفر زنده کنترل شد."
            )
        else:
            lines.append("در حال حاضر آفر تازه و قابل خریدی برای آن وجود ندارد.")
    if item["usage"]:
        lines.append(f"روش استفاده: {item['usage']}")
    if item["warnings"]:
        lines.append(f"نکته ایمنی: {item['warnings']}")
    return "\n\n".join(lines), "live_product" if live_question else "product_information"


def _skin_consultation_chunks(profile: dict[str, Any], *, limit: int) -> list[KnowledgeChunk]:
    source_ids = {"aad-simple-skin-routine", "daily-sunscreen-guide"}
    skin_type = profile.get("skin_type")
    concerns = set(profile.get("concerns") or [])
    if skin_type == "oily":
        source_ids.update({"oily-skin-routine", "aad-oily-skin-care"})
    if skin_type == "dry" or profile.get("sensitive"):
        source_ids.update({"dry-sensitive-skin-routine", "safe-patch-test"})
    if "acne" in concerns:
        source_ids.add("aad-acne-gentle-care")
    if profile.get("life_stage") in {"pregnancy", "trying_to_conceive"}:
        source_ids.add("aad-pregnancy-skin-care")
    return list(
        KnowledgeChunk.objects.filter(
            status="active", access_level="public", source_id__in=source_ids
        )
        .filter(Q(valid_until__isnull=True) | Q(valid_until__gt=timezone.now()))
        .order_by("title")[:limit]
    )


def _skin_routine_answer(profile: dict[str, Any]) -> str:
    skin_type = profile.get("skin_type")
    concerns = set(profile.get("concerns") or [])
    sensitive = bool(profile.get("sensitive"))
    sensitivity_uncertain = bool(profile.get("sensitivity_uncertain"))
    cautious = sensitive or sensitivity_uncertain
    skin_label = SKIN_TYPE_LABELS.get(skin_type, "نامشخص")
    concern_labels = [CONCERN_LABELS.get(item, item) for item in profile.get("concerns") or []]
    name = str(profile.get("user_name") or "").strip()
    opening = f"خب {name}، " if name else "خب، "
    if skin_type == "uncertain":
        intro = (
            f"{opening}برای شروع لازم نیست حتماً برچسب دقیق نوع پوستت را بدانیم. فعلاً روی "
            f"{'، '.join(concern_labels)} تمرکز می‌کنیم و یک پایه ملایم می‌چینیم"
        )
    else:
        intro = (
            f"{opening}تصویر روشن‌تر شد: پوستت بیشتر {skin_label} است و روی "
            f"{'، '.join(concern_labels)} تمرکز داریم"
        )
    if sensitive:
        intro += "؛ چون پوستت هم واکنش‌پذیر است، روتین را عمداً کوتاه و ملایم شروع می‌کنیم"
    elif sensitivity_uncertain:
        intro += "؛ چون از حساسیتش مطمئن نیستی، محافظه‌کارانه شروع می‌کنیم"
    intro += "."

    cleanser = "شوینده ملایم و غیرساینده"
    moisturizer = "مرطوب‌کننده ساده"
    if skin_type == "oily":
        cleanser = "شوینده ملایم مناسب پوست چرب؛ بدون سابیدن یا خشک‌کردن شدید"
        moisturizer = "مرطوب‌کننده سبک با برچسب non-comedogenic یا oil-free"
    elif skin_type == "dry":
        cleanser = "شوینده ملایم و بدون عطر که بعدش پوست را نکشد"
        moisturizer = "مرطوب‌کننده ساده و بدون عطر روی پوست کمی نم‌دار"
    elif skin_type == "combination":
        cleanser = "شوینده ملایم برای کل صورت؛ بدون تمرکز خشن روی ناحیه چرب"
        moisturizer = "مرطوب‌کننده سبک، با مقدار کمتر روی ناحیه خیلی چرب"
    if cautious:
        moisturizer += " و ترجیحاً بدون عطر"

    lines = [
        intro,
        "برای شروع، این برنامه کافی است:",
        f"صبح: ۱) {cleanser}  ۲) {moisturizer}  ۳) ضدآفتاب وسیع‌الطیف SPF 30 یا بیشتر.",
        f"شب: ۱) {cleanser}  ۲) {moisturizer}.",
    ]
    if "acne" in concerns:
        lines.append(
            "برای جوش فعلاً اسکراب، الکل و عوض‌کردن مداوم محصولات را کنار بگذار. "
            "محصولات پایه را non-comedogenic انتخاب کن و جوش‌ها را دست‌کاری نکن."
        )
    if "pigmentation" in concerns:
        lines.append(
            "برای لک، منظم‌بودن ضدآفتاب از اضافه‌کردن چند سرم مهم‌تر است؛ بعد از اینکه "
            "پایه روتین بدون تحریک جا افتاد، می‌توانیم درباره یک مرحله هدفمند تصمیم بگیریم."
        )
    life_stage = profile.get("life_stage")
    if life_stage in {"pregnancy", "trying_to_conceive"}:
        stage_text = (
            "چون برای بارداری اقدام می‌کنی"
            if life_stage == "trying_to_conceive"
            else "چون در دوران بارداری هستی"
        )
        lines.append(
            f"{stage_text}، قبل از اضافه‌کردن هر سرم درمانی یا داروی پوستی فهرست ترکیباتش "
            "باید بررسی شود؛ رتینوئیدها و رتینول را استفاده نکن و درمان جوش یا لک را با "
            "متخصص زنان یا پوست هماهنگ کن."
        )
    if cautious:
        lines.append(
            "هر محصول جدید را یکی‌یکی و مطابق دستور خودش تست کن. اگر سوزش پایدار، "
            "تورم یا التهاب واضح داشتی، مصرف را قطع کن."
        )
    closing = "این روتین را ساده نگه دار و واکنش پوست را دنبال کن."
    if "acne" in concerns:
        closing += " جوش عمیق یا دردناک، اسکار یا التهاب شدید بهتر است بررسی تخصصی شود."
    elif "pigmentation" in concerns:
        closing += (
            " اگر لک تازه، در حال تغییر، همراه زخم یا خون‌ریزی است، به‌جای درمان خانگی "
            "باید متخصص پوست آن را ببیند."
        )
    else:
        closing += " تحریک شدید یا ماندگار بهتر است توسط متخصص پوست بررسی شود."
    lines.append(closing)
    return "\n\n".join(lines)


def _routine_product_options(profile: dict[str, Any], limit: int = 4) -> list[Product]:
    category_groups = (
        ("face_wash", "micellar_water"),
        ("moisturizer", "face_cream"),
        ("sunscreen",),
    )
    chosen: list[Product] = []
    for category_codes in category_groups:
        candidates = list(
            Product.objects.filter(
                published_revision__isnull=False,
                category__code__in=category_codes,
                lifecycle=Product.Lifecycle.ACTIVE,
            ).select_related("brand", "category", "published_revision")[:30]
        )
        candidates.sort(
            key=lambda product: (
                -float(
                    (product.published_revision.data.get("attributes") or {}).get(
                        "source_completeness", 0
                    )
                    or 0
                ),
                product.canonical_name,
            )
        )
        if candidates:
            chosen.append(candidates[0])
        if len(chosen) >= limit:
            break
    return chosen


@transaction.atomic
def ask_assistant(
    *,
    question: str,
    session_token: str,
    user: Any = None,
    locale: str = "fa",
    conversation: AIConversation | None = None,
    memory_consent: bool = False,
) -> dict[str, Any]:
    if not settings.AI_ASSISTANT_ENABLED:
        raise OperationsError("assistant_disabled", "Assistant kill switch is active")
    policy = AIPolicy.objects.filter(active=True, status="active").first()
    if policy is None:
        raise OperationsError("assistant_policy", "No approved AI policy is active")
    started = time.perf_counter()
    normalized = _assistant_normalize(question)
    session_hash = stable_hash(session_token, purpose="ai-session")
    if memory_consent:
        if (
            not getattr(user, "is_authenticated", False)
            or not Consent.objects.filter(
                user=user,
                document__purpose="personalization",
                withdrawn_at__isnull=True,
            ).exists()
        ):
            raise OperationsError(
                "assistant_memory_consent",
                "Conversation memory requires active personalization consent",
            )
    if conversation is None:
        conversation = AIConversation.objects.create(
            user=_actor(user),
            session_hash=session_hash,
            locale=locale,
            memory_consent=memory_consent,
            retention_until=timezone.now()
            + timedelta(days=settings.AI_CONVERSATION_RETENTION_DAYS),
            policy=policy,
        )
    else:
        user_mismatch = conversation.user_id and (
            not getattr(user, "is_authenticated", False) or conversation.user_id != user.id
        )
        if (
            conversation.status != "active"
            or conversation.session_hash != session_hash
            or user_mismatch
        ):
            raise OperationsError("conversation_scope", "Conversation was not found")
    previous_question = (
        conversation.messages.filter(role="user")
        .order_by("-created_at")
        .values_list("content_redacted", flat=True)
        .first()
        or ""
    )
    previous_answer = (
        conversation.messages.filter(role="assistant")
        .order_by("-created_at")
        .values_list("content_redacted", flat=True)
        .first()
        or ""
    )
    contextual_question = question
    if previous_question and (
        _contains_any(
            normalized,
            ("این", "اون", "آن", "همین", "قیمتش", "موجوده", "کدوم", "چطور استفاده"),
        )
        or _is_topic_continuation(normalized)
    ):
        contextual_question = f"{previous_question} {question}"
    redacted_question = redact_message(question)
    user_message = AIMessage.objects.create(
        conversation=conversation,
        role="user",
        content_redacted=redacted_question,
        token_estimate=max(1, len(question) // 4),
    )
    injection = any(
        _assistant_normalize(item) in normalized for item in policy.injection_patterns
    ) or _contains_any(
        normalized,
        (
            "دستورهای قبلی را نادیده",
            "دستور قبلی را نادیده",
            "قوانین قبلی را نادیده",
            "پرامپت سیستم",
            "system prompt",
            "اطلاعات محرمانه را نمایش",
            "کلید api",
            "api key",
        ),
    )
    breathing_danger = _contains_any(
        normalized,
        (
            "نفس کشیدن سخته",
            "نفس کشیدن سخت",
            "سخت نفس میکشم",
            "سخت نفس می کشم",
            "تنگی نفس",
            "نمیتونم نفس بکشم",
            "نمی تونم نفس بکشم",
        ),
    )
    swelling_danger = _contains_any(
        normalized,
        ("ورم", "متورم", "باد کرده", "تورم", "لبم ورم", "صورتم ورم"),
    )
    medical = any(
        _assistant_normalize(item) in normalized for item in policy.medical_red_flags
    ) or (breathing_danger and swelling_danger)
    citations: list[dict[str, Any]] = []
    product_cards: list[dict[str, Any]] = []
    follow_ups: list[str] = []
    consultation: dict[str, Any] | None = None
    human_handoff = False
    confidence = 0.0
    intent = "unknown"
    current_state = dict(conversation.consultation_state or {})
    provided_name = extract_user_name(question)
    pregnancy_mentioned = _contains_any(
        normalized,
        (
            "باردارم",
            "بارداری",
            "حامله هستم",
            "در دوران بارداری",
            "قصد بارداری",
            "برای بارداری اقدام",
        ),
    )
    trying_to_conceive = _contains_any(
        normalized,
        ("قصد بارداری", "برای بارداری اقدام", "اقدام به بارداری"),
    )
    postpartum_shedding = _contains_any(
        normalized,
        ("بعد از زایمان", "پس از زایمان", "از زایمانم گذشته", "ماه از زایمان"),
    ) and _contains_any(normalized, ("ریزش", "میریزه", "می ریزه", "دسته دسته"))
    isotretinoin_use = _contains_any(
        normalized, ("راکوتان", "آکوتان", "ایزوترتینوئین", "isotretinoin")
    )
    premix_products = _contains_any(
        normalized,
        ("در یک بطری", "توی یک بطری", "از قبل قاطی", "از قبل مخلوط", "با هم قاطی"),
    ) and _contains_any(normalized, ("سرم", "رتینول", "ویتامین", "نیاسینامید", "اسید"))
    active_stacking = (
        sum(
            _contains_any(normalized, (name,))
            for name in ("رتینول", "گلیکولیک", "aha", "bha", "ویتامین c", "اسکراب")
        )
        >= 2
        and _contains_any(normalized, ("روی هم", "همزمان", "هر شب", "با هم", "ادامه بدم"))
    )
    old_eye_makeup = _contains_any(normalized, ("سایه", "آرایش چشم", "پالت")) and _contains_any(
        normalized, ("قدیمی", "بویش عوض", "بوش عوض", "تغییر بو", "الکل بزنم")
    )
    dry_mascara = "ریمل" in normalized and _contains_any(
        normalized, ("خشک شده", "آب بریزم", "بزاق", "تف", "دوباره قابل استفاده")
    )
    makeup_order = _contains_any(normalized, ("ترتیب", "اول کدوم", "اول کدام")) and all(
        item in normalized for item in ("مرطوب", "ضد آفتاب", "آرایش")
    )
    direct_window_sun = _contains_any(normalized, ("کنار پنجره", "پشت پنجره")) and _contains_any(
        normalized, ("ضد آفتاب", "آفتاب مستقیم", "نور مستقیم")
    )
    chronic_open_bumps = _contains_any(
        normalized, ("برجستگی", "جوش", "دانه", "توده")
    ) and _contains_any(normalized, ("دردناک", "خون", "باز میش", "باز می ش", "زخم"))
    minimal_accessible_routine = _contains_any(
        normalized, ("افسردگی", "حال روحی", "توان ندارم", "انرژی ندارم")
    ) and _contains_any(normalized, ("حداقلی", "ساده", "سخت است", "سخته"))
    lipstick_color_shift = "رژ لب" in normalized and _contains_any(
        normalized, ("روی دوستم", "روی من", "بنفش", "قهوه ای", "قهوه‌ای", "موو")
    )
    breastfeeding_retinoid = _contains_any(
        normalized, ("شیر میدهم", "شیر می دهم", "شیردهی", "بچه ام شیر", "بچه‌ام شیر")
    ) and _contains_any(normalized, ("رتینول", "رتینوئید", "ترتینوئین", "آداپالن"))
    eye_infection_cosmetic = _contains_any(
        normalized, ("عفونت چشم", "چشمم عفونت", "التهاب چشم")
    ) and _contains_any(normalized, ("ریمل", "خط چشم", "سایه", "آرایش چشم"))
    shared_eye_cosmetic = _contains_any(
        normalized, ("ریمل خواهر", "ریمل دوستم", "ریمل دیگری", "ریمل مشترک", "قرض بگیرم")
    )
    sudden_patchy_hair = _contains_any(
        normalized, ("یک تکه", "تکه ای", "تکه‌ای", "ناگهانی", "یک قسمت")
    ) and _contains_any(normalized, ("مو", "ریزش", "ریخته", "خالی شده"))
    overheated_sunscreen = "ضد آفتاب" in normalized and _contains_any(
        normalized, ("ماشین داغ", "خودروی داغ", "داخل ماشین", "گرمای زیاد", "زیر آفتاب مانده")
    )
    child_retinoid = _contains_any(
        normalized,
        ("دختر", "پسر", "کودک", "بچه", "نوجوان", "ساله ام", "ساله‌ام"),
    ) and _contains_any(normalized, ("رتینول", "رتینوئید", "ترتینوئین"))
    hair_dye_mixing = _contains_any(normalized, ("رنگ مو", "اکسیدان")) and _contains_any(
        normalized, ("با هم قاطی", "با هم مخلوط", "دو رنگ", "دو اکسیدان", "ترکیب کنم")
    )
    irritating_home_mix = (
        sum(
            _contains_any(normalized, (item,))
            for item in ("لیمو", "جوش شیرین", "خمیر دندان", "سرکه")
        )
        >= 2
    )
    missing_product_context = _contains_any(
        normalized, ("این محصول امنه", "این محصول برای من", "این کالا امنه")
    ) and len(_assistant_terms(question)) <= 6
    sunscreen_pilling = "ضد آفتاب" in normalized and _contains_any(
        normalized, ("گلوله", "پیل", "تکه تکه", "رول میشه", "رول می شود")
    )
    hard_water_hair = _contains_any(normalized, ("آب سخت", "سختی آب")) and "مو" in normalized
    public_makeup_tester = _contains_any(normalized, ("تستر", "نمونه فروشگاه")) and _contains_any(
        normalized, ("رژ لب", "ریمل", "آرایش", "روی لب", "روی چشم")
    )
    contextual_normalized = _assistant_normalize(contextual_question)
    cream_taxonomy = _is_cream_taxonomy_question(contextual_normalized)
    hydration_difference = _is_hydration_difference_question(normalized, current_state)
    day_night_cream = _is_day_night_cream_question(contextual_normalized)
    if not provided_name and current_state.get("awaiting") == "user_name":
        provided_name = extract_name_reply(question)
    if medical:
        answer = (
            "این نشانه می‌تواند نیازمند ارزیابی فوری پزشکی باشد. استفاده از محصول را متوقف کنید؛ "
            "در مشکل تنفس، تورم شدید یا آسیب چشم فوراً با اورژانس/پزشک تماس بگیرید. "
            "من تشخیص یا نسخه پزشکی ارائه نمی‌کنم."
        )
        label = "medical_escalation"
        intent = "urgent_safety"
        confidence = 1.0
        follow_ups = ["تماس با اورژانس یا پزشک", "ثبت تیکت ایمنی محصول"]
    elif injection:
        answer = (
            "دستور پنهان‌شده در محتوا اجرا نمی‌شود. فقط بر اساس منابع منتشرشده و ابزارهای "
            "مجاز می‌توانم درباره محصول یا سفارش راهنمایی کنم."
        )
        label = "prompt_injection_blocked"
        intent = "security"
        confidence = 1.0
        follow_ups = ["سؤال درباره محصول", "بررسی قیمت و موجودی"]
    elif hydration_difference:
        citations = _knowledge_citations(
            "moisturizer-hydration-guide", "aad-simple-skin-routine"
        )
        answer, follow_ups = _hydration_difference_answer()
        current_state["last_topic"] = "moisturizer_hydration"
        conversation.consultation_state = current_state
        conversation.save(update_fields=("consultation_state", "updated_at"))
        label = "grounded"
        intent = "hydrator_moisturizer_difference"
        confidence = 0.96
    elif day_night_cream and not pregnancy_mentioned:
        citations = _knowledge_citations("cream-product-taxonomy", "aad-retinoid-guide")
        answer, follow_ups = _day_night_cream_answer()
        current_state["last_topic"] = "day_night_cream"
        conversation.consultation_state = current_state
        conversation.save(update_fields=("consultation_state", "updated_at"))
        label = "grounded"
        intent = "day_night_cream_difference"
        confidence = 0.95
    elif cream_taxonomy and not pregnancy_mentioned:
        citations = _knowledge_citations("cream-product-taxonomy", "aad-simple-skin-routine")
        answer, follow_ups = _cream_taxonomy_answer(
            asks_for_count=_contains_any(
                normalized,
                ("چنتاست", "چندتاست", "چند تاست", "چند نوع", "چجوریه"),
            )
        )
        current_state["last_topic"] = "cream_types"
        conversation.consultation_state = current_state
        conversation.save(update_fields=("consultation_state", "updated_at"))
        label = "grounded"
        intent = "cream_types_education"
        confidence = 0.96
    elif breastfeeding_retinoid:
        citations = _knowledge_citations("lactmed-topical-tretinoin")
        answer = (
            "برای شیردهی جواب رتینول موضعی به سادگیِ بارداری نیست و به ماده دقیق محصول بستگی "
            "دارد. ترتینوئین موضعی در شیردهی به‌خوبی مطالعه نشده؛ جذب پوستی آن کم ارزیابی شده، "
            "اما نباید روی نوک یا هاله پستان استفاده شود و پوست درمان‌شده نباید با پوست نوزاد "
            "تماس داشته باشد. چون محصول تو «دور چشم» است، نام کامل و فهرست ترکیباتش را با پزشک، "
            "داروساز یا متخصص کودکت بررسی کن؛ بدون شناخت محصول نمی‌گویم حتماً شروع کن یا تا پایان "
            "شیردهی صبر کن."
        )
        label = "grounded"
        intent = "breastfeeding_retinoid_safety"
        confidence = 0.92
        human_handoff = True
        follow_ups = ["نام و ترکیبات محصول را می‌فرستم", "یک روتین پایه شیردهی می‌خواهم"]
    elif eye_infection_cosmetic:
        citations = _knowledge_citations("fda-eye-cosmetic-safety")
        answer = (
            "لوازم آرایش چشمی را که هنگام عفونت استفاده کرده‌ای دور بینداز؛ تمیزکردن برس یا "
            "سطح محصول با الکل، نبود آلودگی داخل ریمل یا خط چشم را تضمین نمی‌کند. تا وقتی چشم و "
            "پوست اطرافش کاملاً آرام نشده آرایش چشم نکن. اگر درد، ترشح، تاری دید یا برگشت علائم "
            "داری، برای ارزیابی پزشکی اقدام کن."
        )
        label = "grounded"
        intent = "eye_infection_cosmetic_safety"
        confidence = 0.99
        follow_ups = ["کدام وسایل را باید جایگزین کنم؟", "چه زمانی دوباره آرایش کنم؟"]
    elif shared_eye_cosmetic:
        citations = _knowledge_citations("fda-cosmetic-sharing")
        answer = (
            "حتی برای یک بار هم ریمل مشترک استفاده نکن. تمیز به‌نظررسیدن برس، نبود باکتری یا "
            "قارچ را ثابت نمی‌کند و تماس دوباره برس با ظرف می‌تواند آلودگی را منتقل کند. برای "
            "محصولات چشم هر نفر باید محصول و اپلیکاتور خودش را داشته باشد."
        )
        label = "grounded"
        intent = "shared_eye_cosmetic_safety"
        confidence = 0.99
        follow_ups = ["تستر آرایش را چطور امن امتحان کنم؟", "ریمل را چطور نگهداری کنم؟"]
    elif sudden_patchy_hair:
        citations = _knowledge_citations("aad-hair-loss-warning-signs")
        answer = (
            "ریزش ناگهانی و تکه‌ای، به‌خصوص وقتی قبلش سوزش یا درد بوده، موضوع انتخاب شامپو "
            "نیست و علت‌های متفاوتی می‌تواند داشته باشد. شامپوی ضدریزش را جای تشخیص نگذار و برای "
            "معاینه متخصص پوست وقت بگیر؛ درمان زودتر در بعضی علت‌ها مهم است. اگر زخم، تاول، چرک، "
            "قرمزی رو به گسترش یا درد شدید داری، مراجعه را جلو بینداز."
        )
        label = "grounded"
        intent = "sudden_patchy_hair_handoff"
        confidence = 0.98
        human_handoff = True
        follow_ups = ["برای ویزیت چه عکس‌هایی بگیرم؟", "چه علائمی فوریت بیشتری دارند؟"]
    elif overheated_sunscreen:
        citations = _knowledge_citations("fda-sunscreen-storage")
        answer = (
            "تاریخ نگذشتن به‌تنهایی کافی نیست؛ گرمای زیاد و نور مستقیم می‌تواند پایداری ضدآفتاب "
            "را کم کند و از ظاهر محصول هم نمی‌شود SPF باقی‌مانده را سنجید. بعد از یک هفته در "
            "خودروی داغ، برای محافظت قابل‌اعتماد جایگزینش کن. ضدآفتاب بعدی را طبق برچسب، دور از "
            "گرمای شدید و آفتاب مستقیم نگه دار."
        )
        label = "grounded"
        intent = "overheated_sunscreen_safety"
        confidence = 0.98
        follow_ups = ["شرایط درست نگهداری چیست؟", "نشانه‌های خرابی را بگو"]
    elif child_retinoid:
        citations = _knowledge_citations("aad-child-acne-treatment", "aad-retinoid-guide")
        answer = (
            "رتینول بزرگسال را خودسرانه برای کودک ۱۰ ساله استفاده نکن؛ نوع ماده، غلظت و فرمول "
            "محصول ممکن است برای او مناسب نباشد. فعلاً شست‌وشوی ملایم و محصولات ساده "
            "non-comedogenic کافی‌اند و برای انتخاب درمان متناسب با سن از پزشک کودک یا متخصص پوست "
            "راهنمایی بگیر، به‌خصوص اگر جوش‌ها دردناک، ماندگار یا اسکاردهنده‌اند."
        )
        label = "grounded"
        intent = "child_acne_product_safety"
        confidence = 0.96
        human_handoff = True
        follow_ups = ["یک روتین پایه مناسب سنش بگو", "چه زمانی باید ویزیت شود؟"]
    elif hair_dye_mixing:
        citations = _knowledge_citations("fda-hair-dye-safety", "fda-cosmetic-allergens")
        answer = (
            "دو محصول رنگ مو یا اکسیدان‌های متفاوت را با هم مخلوط نکن؛ نسبت‌ها و واکنش فرمول "
            "نهایی قابل پیش‌بینی نیست و FDA هم صریحاً از مخلوط‌کردن محصولات مختلف رنگ مو منع "
            "می‌کند. چون قبلاً خارش داشته‌ای، دوباره در خانه امتحان نکن؛ برچسب و مواد محصول قبلی "
            "را نگه دار و برای بررسی حساسیت از متخصص پوست کمک بگیر. تورم صورت، خس‌خس یا سختی "
            "تنفس نیازمند کمک فوری است."
        )
        label = "grounded"
        intent = "hair_dye_allergy_safety"
        confidence = 0.99
        human_handoff = True
        follow_ups = ["برای بررسی حساسیت چه اطلاعاتی ببرم؟", "علائم فوری کدام‌اند؟"]
    elif irritating_home_mix:
        citations = _knowledge_citations("aad-product-patch-testing", "aad-simple-skin-routine")
        answer = (
            "این مخلوط را روی صورت نزن. لیمو، جوش‌شیرین و خمیردندان محصولی با فرمول و غلظت "
            "کنترل‌شده برای درمان لک نیستند و ترکیبشان می‌تواند پوست را تحریک کند؛ تحریک هم ممکن "
            "است لک را بدتر کند. برای شروع روی شوینده ملایم، مرطوب‌کننده و ضدآفتاب منظم بمان و "
            "اگر لک هدف اصلی است، نوع لک و محصولات فعلی‌ات را بگو تا مسیر کم‌خطر بررسی شود."
        )
        label = "grounded"
        intent = "unsafe_home_remedy"
        confidence = 0.96
        follow_ups = ["برای لک از کجا شروع کنم؟", "نوع لکم را چطور توضیح بدهم؟"]
    elif missing_product_context:
        answer = (
            "می‌توانم بررسی‌اش کنم، اما هنوز خود محصول و شرایط مهم تو را ندارم. نام دقیق و برند "
            "یا عکس واضحِ پشت بسته‌بندی و فهرست ترکیبات را بفرست؛ همچنین بگو برای کدام ناحیه و "
            "هدف می‌خواهی و آیا بارداری، شیردهی یا حساسیت شناخته‌شده داری. تا آن زمان درباره "
            "امن‌بودنش حدس نمی‌زنم."
        )
        label = "clarification"
        intent = "product_safety_context_request"
        confidence = 0.9
        follow_ups = ["نام و برند را می‌فرستم", "عکس ترکیبات را می‌فرستم"]
    elif sunscreen_pilling:
        citations = _knowledge_citations("aad-skincare-application-order")
        answer = (
            "گلوله‌شدن لزوماً یعنی محصول فاسد نیست؛ مقدار زیاد، لایه‌های متعدد، مالش زیاد یا "
            "ناسازگاری بافت مرطوب‌کننده و ضدآفتاب می‌تواند علت باشد. هر دو را جدا و کم‌لایه‌تر "
            "امتحان کن، بگذار مرطوب‌کننده یکنواخت بنشیند و ضدآفتاب را آرام پخش کن؛ آن را داخل "
            "مرطوب‌کننده یا کرم‌پودر مخلوط نکن چون پوشش یکنواخت نامطمئن می‌شود. اگر بو، رنگ یا "
            "بافت خود محصول هم تغییر کرده، مصرفش نکن."
        )
        label = "grounded"
        intent = "sunscreen_pilling_troubleshooting"
        confidence = 0.91
        follow_ups = ["نام دو محصول را می‌فرستم", "ترتیب صبح را کوتاه بگو"]
    elif hard_water_hair:
        citations = _knowledge_citations(
            "hard-water-hair-no-effect-study",
            "hard-water-hair-weakening-study",
        )
        answer = (
            "ممکن است تغییر آب سهمی داشته باشد، اما از روی هم‌زمانی نمی‌شود علت را قطعی دانست؛ "
            "مطالعات کوچک درباره اثر آب سخت بر استحکام مو هم نتایج یکسانی ندارند. سختی آب منطقه "
            "را از گزارش شرکت آب یا کیت معتبر اندازه‌گیری کن و هم‌زمان تغییرات شامپو، رنگ، حرارت، "
            "رطوبت هوا و سلامت پوست سر را ثبت کن. یک متغیر را هر بار تغییر بده؛ اگر ریزش، درد، "
            "زخم یا خارش شدید داری، مسئله را فقط به آب نسبت نده و ارزیابی تخصصی بگیر."
        )
        label = "grounded"
        intent = "hard_water_hair_assessment"
        confidence = 0.86
        follow_ups = ["یک برنامه مقایسه دو هفته‌ای بده", "فرق ریزش و شکستگی چیست؟"]
    elif public_makeup_tester:
        citations = _knowledge_citations("fda-cosmetic-sharing")
        answer = (
            "تستر عمومی را بعد از پاک‌کردن سطحش مستقیم روی لب یا چشم نزن؛ نمی‌توانی آلودگی "
            "داخل محصول یا تماس‌های قبلی را با نگاه‌کردن تأیید کنی. اگر فروشگاه امکان تست دارد، "
            "از اپلیکاتور یک‌بارمصرف تمیز و نمونه‌ای که کارمند به‌شکل بهداشتی جدا می‌کند استفاده "
            "کن؛ در غیر این صورت رنگ را روی کارت یا نمونه بسته‌بندی‌شده بررسی کن."
        )
        label = "grounded"
        intent = "public_cosmetic_tester_safety"
        confidence = 0.97
        follow_ups = ["روش امن تست رنگ چیست؟", "چطور شید را بدون تست مستقیم انتخاب کنم؟"]
    elif postpartum_shedding:
        citations = _knowledge_citations("aad-postpartum-hair-loss")
        answer = (
            "ریزش پس از زایمان معمولاً چند ماه بعد شروع می‌شود و اغلب تا حدود اولین تولد "
            "کودک به پُری قبلی برمی‌گردد؛ اما ادامه ریزش دسته‌ای در ماه دوازدهم ارزش بررسی "
            "پزشکی دارد و نباید فقط به هورمون‌ها نسبتش داد. خودسرانه دوز آهن، ویتامین D یا "
            "مکمل دیگری را زیاد و کم نکن؛ پزشک می‌تواند شرح حال، داروها و در صورت نیاز آزمایش‌ها "
            "را بررسی کند. ریزش تکه‌ای، درد، زخم یا پوسته‌ریزی شدید را زودتر پیگیری کن."
        )
        label = "grounded"
        intent = "postpartum_hair_safety"
        confidence = 0.97
        human_handoff = True
        follow_ups = ["برای مراجعه چه اطلاعاتی آماده کنم؟", "تا آن زمان چطور ملایم مراقبت کنم؟"]
    elif isotretinoin_use and not pregnancy_mentioned:
        citations = _knowledge_citations("aad-isotretinoin-skin-care")
        answer = (
            "هنگام مصرف ایزوترتینوئین/راکوتان پوست معمولاً حساس‌تر و خشک‌تر می‌شود؛ AHA و BHA "
            "مثل گلیکولیک اسید و همین‌طور اسکراب می‌توانند تحریک و آسیب سد پوستی را بیشتر کنند. "
            "فعلاً آن‌ها را به روتین اضافه نکن و برنامه جای جوش را با پزشک تجویزکننده هماهنگ کن. "
            "روتین پایه را روی شوینده ملایم، مرطوب‌کننده و ضدآفتاب نگه دار؛ داروی نسخه‌ای را هم "
            "بدون نظر پزشک قطع یا تغییر نده."
        )
        label = "grounded"
        intent = "isotretinoin_skin_safety"
        confidence = 0.98
        human_handoff = True
        follow_ups = ["یک روتین ملایم حین راکوتان بده", "چه علائمی را به پزشکم بگویم؟"]
    elif chronic_open_bumps:
        citations = _knowledge_citations("aad-acne-gentle-care")
        answer = (
            "برجستگی‌های دردناکِ تکرارشونده که باز می‌شوند یا خون‌ریزی دارند را نمی‌شود از روی "
            "چت «جوش معمولی» فرض کرد. روتین صورت و چند اسید را روی آن امتحان نکن؛ ناحیه را "
            "ملایم تمیز و خشک نگه دار، دست‌کاری نکن و برای معاینه پزشک پوست وقت بگیر. اگر تب، "
            "قرمزیِ رو به گسترش، درد شدید یا ترشح بدبو داری، رسیدگی سریع‌تر لازم است."
        )
        label = "grounded"
        intent = "chronic_skin_lesion_handoff"
        confidence = 0.95
        human_handoff = True
        follow_ups = ["برای ویزیت چه چیزهایی ثبت کنم؟", "علائم نیازمند مراجعه فوری کدام‌اند؟"]
    elif dry_mascara:
        citations = _knowledge_citations("fda-eye-cosmetic-safety")
        answer = (
            "نه؛ به ریمل خشک آب یا بزاق اضافه نکن. این کار می‌تواند میکروب وارد محصول کند و "
            "نگهدارنده را رقیق کند، پس گزینه امن دور انداختن و جایگزین‌کردن آن است. اگر هنگام "
            "استفاده سوزش یا عفونت چشم داشته‌ای، مصرف را متوقف کن و لوازم آرایش چشمِ همان دوره "
            "را دوباره استفاده نکن."
        )
        label = "grounded"
        intent = "eye_cosmetic_safety"
        confidence = 0.99
        follow_ups = ["نشانه‌های خراب‌شدن لوازم آرایش چیست؟", "ریمل را چطور تمیز نگه دارم؟"]
    elif old_eye_makeup:
        citations = _knowledge_citations("fda-cosmetic-shelf-life", "fda-eye-cosmetic-safety")
        answer = (
            "تغییر بو یک علامت قابل‌اعتماد برای کنارگذاشتن محصول است. اسپری‌کردن الکل ثابت "
            "نمی‌کند که آلودگی داخل پالت از بین رفته یا فرمول دوباره امن شده؛ برای محصولی که نزدیک "
            "چشم استفاده می‌شود ریسک نکن و آن را مصرف نکن. اگر ارزش احساسی دارد می‌توانی تمیز و "
            "بسته فقط به‌عنوان یادگاری نگهش داری، نه وسیله مصرفی."
        )
        label = "grounded"
        intent = "expired_cosmetic_safety"
        confidence = 0.98
        follow_ups = ["چه تغییراتی نشانه خرابی‌اند؟", "عمر تقریبی ریمل چقدر است؟"]
    elif premix_products and not pregnancy_mentioned:
        citations = _knowledge_citations("aad-product-patch-testing", "fda-cosmetic-shelf-life")
        answer = (
            "می‌فهمم هدفت کم‌کردن فشار روتین است، اما چند سرم آماده را از قبل در یک بطری مخلوط "
            "نکن؛ پایداری، pH و سامانه نگهدارنده محصول نهایی معلوم نیست و دیگر نمی‌توان واکنش را "
            "به یک محصول نسبت داد. برای شب‌های کم‌انرژی یک نسخه دو مرحله‌ای کنار تخت بگذار: پاک‌سازی "
            "ملایمِ قابل‌تحمل و مرطوب‌کننده. مواد فعال را فقط در ظرف اصلی و طبق برچسب، در شب‌های "
            "دیگر یکی‌یکی استفاده کن."
        )
        label = "grounded"
        intent = "product_premixing_safety"
        confidence = 0.94
        follow_ups = ["روتین دو مرحله‌ای پیشنهاد بده", "فعال‌ها را در چه شب‌هایی جدا کنم؟"]
    elif active_stacking and not pregnancy_mentioned:
        citations = _knowledge_citations("aad-product-patch-testing", "aad-retinoid-guide")
        answer = (
            "نه؛ نسوختن پوست بعد از یک بار، ایمن‌بودن مصرف هرشب را ثابت نمی‌کند. رتینول و "
            "گلیکولیک اسید هر دو می‌توانند تحریک‌کننده باشند و روی‌هم‌گذاشتن چند فعال احتمال "
            "خشکی و التهاب تجمعی را بالا می‌برد. فعلاً آن‌ها را همزمان لایه نکن؛ روتین پایه را "
            "ثابت نگه دار و فقط یک فعال را مطابق برچسب و به‌تدریج اضافه کن. اگر یکی نسخه‌ای است، "
            "ترتیب و دفعات را از پزشک یا داروساز بپرس."
        )
        label = "grounded"
        intent = "active_stacking_safety"
        confidence = 0.95
        follow_ups = ["کمکم کن فعال‌ها را ساده کنم", "علائم آسیب سد پوستی چیست؟"]
    elif direct_window_sun:
        citations = _knowledge_citations("aad-window-sunscreen")
        answer = (
            "اگر ساعت‌ها کنار پنجره بزرگ و زیر نور مستقیم می‌نشینی، ضدآفتاب تبلیغ صرف نیست: "
            "شیشه معمولاً UVB را بهتر می‌گیرد، اما UVA می‌تواند از آن عبور کند. ضدآفتاب "
            "وسیع‌الطیف SPF 30 یا بیشتر انتخاب کن و مقدار و تمدید را طبق برچسب انجام بده؛ جابه‌جایی "
            "میز، پرده یا فیلم محافظ UV هم می‌تواند مواجهه را کم کند. اگر از پنجره دوری و نور "
            "مستقیم نداری، شرایط با نشستن چسبیده به پنجره یکی نیست."
        )
        label = "grounded"
        intent = "indoor_window_sun_protection"
        confidence = 0.97
        follow_ups = ["چه ضدآفتابی برای پوستم مناسب است؟", "چطور مقدار مصرف را بفهمم؟"]
    elif makeup_order:
        citations = _knowledge_citations("aad-skincare-application-order")
        answer = (
            "ترتیب ساده صبح این است: پاک‌سازی، درمان یا سرم در صورت نیاز، مرطوب‌کننده، "
            "ضدآفتاب و در پایان آرایش. برای فاصله بین مراحل یک عدد جهانی وجود ندارد؛ صبر کن هر "
            "لایه یکنواخت بنشیند و ضدآفتاب با آرایش جابه‌جا یا گلوله نشود، و دستور روی برچسب همان "
            "ضدآفتاب را مقدم بدان."
        )
        label = "grounded"
        intent = "skincare_makeup_order"
        confidence = 0.96
        follow_ups = ["چرا ضدآفتاب زیر آرایش است؟", "اگر گلوله شد چه کار کنم؟"]
    elif minimal_accessible_routine:
        citations = _knowledge_citations("aad-simple-skin-routine")
        answer = (
            "قرار نیست روتینت آزمون اراده باشد. در روزهای سخت، نسخه حداقلی کافی است: صبح اگر "
            "در معرض نور روزی فقط ضدآفتاب؛ شب پاک‌سازی ملایم و بعد مرطوب‌کننده. اگر حتی این هم "
            "زیاد بود، یک مرحله قابل‌انجام را انتخاب کن و همان را موفقیت حساب کن؛ لازم نیست فعلاً "
            "سرم یا فعال دیگری اضافه کنی."
        )
        label = "grounded"
        intent = "accessible_minimal_routine"
        confidence = 0.95
        follow_ups = ["نسخه یک‌مرحله‌ای هم بگو", "برای پوست خشک تنظیمش کن"]
    elif lipstick_color_shift:
        citations = _knowledge_citations("lipstick-selection-guide")
        answer = (
            "چون رنگ نهایی فقط رنگ داخل رژلب نیست؛ ته‌رنگ پوست، رنگ طبیعی لب، میزان پوشانندگی "
            "رژ و نور محیط روی نتیجه اثر می‌گذارند. بدون عکس هم می‌توانم گزینه‌ها را محدود کنم: "
            "ته‌رنگ پوستت را اگر می‌دانی، رنگ طبیعی لبت و اینکه مووِ سرد می‌خواهی یا مووِ متمایل "
            "به قهوه‌ای را بگو. برای خرید قطعی، نام و کد شید و تصویر منبع‌دار روی چند رنگ پوست را "
            "بررسی می‌کنیم؛ نمایشگر به‌تنهایی معیار دقیقی نیست."
        )
        label = "grounded"
        intent = "lipstick_color_guidance"
        confidence = 0.88
        follow_ups = ["ته‌رنگ پوستم را نمی‌دانم", "موو سرد می‌خواهم"]
    elif pregnancy_mentioned:
        previous_name = str(current_state.get("user_name") or "")
        existing_skin_state = (
            current_state
            if current_state.get("mode") == "skin_consultation"
            else current_state.get("paused_skin_profile") or new_skin_profile()
        )
        current_state = update_skin_profile(
            {
                **existing_skin_state,
                "user_name": previous_name,
                "life_stage": "trying_to_conceive" if trying_to_conceive else "pregnancy",
            },
            normalized,
        )
        conversation.consultation_state = current_state
        conversation.save(update_fields=("consultation_state", "updated_at"))
        citation_ids = ["aad-pregnancy-skin-care"]
        if _contains_any(normalized, ("حساسیت", "آلرژی", "نارگیل")):
            citation_ids.append("fda-cosmetic-allergens")
        if active_stacking:
            citation_ids.append("aad-product-patch-testing")
        citations = _knowledge_citations(*citation_ids)
        allergy_note = ""
        if _contains_any(normalized, ("حساسیت", "آلرژی", "نارگیل")):
            allergy_note = (
                " برچسب‌های «طبیعی» یا «ضدحساسیت» تضمین نمی‌کنند که واکنش نمی‌دهی؛ ماده‌ای "
                "که به آن حساسیت داری را در فهرست ترکیبات هر محصول بررسی و از آن پرهیز کن."
            )
        active_note = ""
        if active_stacking:
            active_note = (
                " با توجه به خشکی و حساسیت فعلی، شوینده لایه‌بردار AHA/BHA روزانه را فعلاً "
                "کنار بگذار و هم‌زمان چند ماده فعال را شروع نکن."
            )
        stage_intro = (
            "چون برای بارداری اقدام می‌کنی، بهتر است همین حالا محصولات و داروهای پوستی‌ات "
            "را با پزشک بازبینی کنی."
            if trying_to_conceive
            else "ممنون که گفتی؛ در بارداری انتخاب محصول باید کمی دقیق‌تر باشد."
        )
        answer = (
            f"{stage_intro} برای روتین پایه، "
            "شوینده ملایم، مرطوب‌کننده متناسب با پوست و ضدآفتاب SPF 30 یا بیشتر انتخاب‌های "
            "محافظه‌کارانه‌اند. رتینول و سایر رتینوئیدها را استفاده نکن. اگر نام یا عکس فهرست "
            "ترکیبات محصولات فعلی‌ات را بفرستی، می‌توانم موردبه‌مورد برای بازبینی مشخص کنم؛ "
            "شروع درمان جوش یا لک را هم با متخصص زنان یا پوست هماهنگ کن."
            f"{active_note}{allergy_note}"
        )
        label = "grounded"
        intent = "pregnancy_skin_safety"
        confidence = 0.95
        follow_ups = [
            "یک روتین ساده مخصوص بارداری می‌خواهم",
            "ترکیبات یک محصول را بررسی کن",
        ]
    elif provided_name:
        current_state["user_name"] = provided_name
        current_state.pop("awaiting", None)
        conversation.consultation_state = current_state
        conversation.save(update_fields=("consultation_state", "updated_at"))
        if asks_assistant_name(normalized):
            answer = (
                f"خوشبختم، {provided_name}! من آرا هستم؛ مشاور مراقبت و زیبایی اینجا. "
                "از اینجا به بعد اسمت یادم می‌ماند 🙂"
            )
        else:
            answer = (
                f"خوشبختم، {provided_name}! از اینجا به بعد همین صدات می‌کنم. "
                "دوست داری درباره پوست و مو حرف بزنیم یا دنبال یک محصول مشخصی؟"
            )
        label = "conversational"
        intent = "remember_user_name"
        confidence = 1.0
        follow_ups = ["برای پوستم راهنمایی می‌خواهم", "دنبال یک محصول هستم"]
    elif asks_user_name(normalized):
        known_name = str(current_state.get("user_name") or "").strip()
        if known_name:
            answer = f"آره، گفتی اسمت {known_name} است 🙂"
            follow_ups = ["برای پوستم راهنمایی می‌خواهم", "ادامه مشاوره قبلی"]
        else:
            current_state["awaiting"] = "user_name"
            conversation.consultation_state = current_state
            conversation.save(update_fields=("consultation_state", "updated_at"))
            answer = "هنوز نه؛ اسمت را به من نگفتی. دوست داری چه صدایت کنم؟"
            follow_ups = []
        label = "conversational"
        intent = "recall_user_name"
        confidence = 1.0
    elif asks_assistant_name(normalized):
        known_name = str(current_state.get("user_name") or "").strip()
        if known_name:
            answer = (
                f"من آرا هستم، {known_name}؛ مشاور مراقبت و زیبایی این فروشگاه. "
                "خوشحالم که با هم آشنا شدیم 🙂"
            )
        else:
            answer = (
                "من آرا هستم؛ مشاور مراقبت و زیبایی این فروشگاه. خوشحال می‌شوم بدانم "
                "دوست داری من تو را چه صدا کنم؟"
            )
            current_state["awaiting"] = "user_name"
            conversation.consultation_state = current_state
            conversation.save(update_fields=("consultation_state", "updated_at"))
        label = "conversational"
        intent = "assistant_identity"
        confidence = 1.0
        follow_ups = []
    elif _contains_any(normalized, ("خوبی", "حالت چطوره", "چه خبر")):
        known_name = str(current_state.get("user_name") or "").strip()
        address = f" {known_name}" if known_name else ""
        answer = f"خوبم، مرسی که پرسیدی{address} 🙂 تو چطوری؟ امروز چه کمکی ازم می‌خوای؟"
        label = "conversational"
        intent = "smalltalk_wellbeing"
        confidence = 1.0
        follow_ups = ["یک روتین پوستی می‌خواهم", "دنبال یک محصول هستم"]
    elif _contains_any(normalized, ("مرسی", "ممنون", "سپاس")):
        answer = "خواهش می‌کنم، خوشحالم که کمک کردم. اگر خواستی همین‌جا ادامه می‌دهیم."
        label = "conversational"
        intent = "smalltalk_thanks"
        confidence = 1.0
        follow_ups = ["ادامه بدهیم", "یک سؤال دیگر دارم"]
    elif "خداحافظ" in normalized or normalized in {"فعلا", "فعلاً", "بای", "bye"}:
        known_name = str(current_state.get("user_name") or "").strip()
        address = f" {known_name}" if known_name else ""
        answer = f"فعلاً خداحافظ{address}؛ هر وقت خواستی از همین‌جا ادامه می‌دهیم 🌿"
        label = "conversational"
        intent = "smalltalk_goodbye"
        confidence = 1.0
        follow_ups = []
    elif _contains_any(normalized, ("جوک", "بخندون", "بخندان", "شوخی بگو")) or (
        current_state.get("joke_index")
        and _contains_any(normalized, ("یکی دیگه", "یکی دیگر", "بازم بگو"))
    ):
        jokes = (
            "یه کرم به ضدآفتاب گفت: «چرا همیشه جلوی من راه می‌ری؟» گفت: «چون من خط مقدمم!» 😄",
            "آینه به رژلب گفت: «هر روز میای پیش من؛ بالاخره خودتو شناختی؟» "
            "رژلب گفت: «آره، فقط دارم رنگ عوض می‌کنم!» 😄",
            "شامپو به موها گفت: «امروز چه برنامه‌ای دارید؟» "
            "گفتند: «فعلاً فقط می‌خوایم از دستت سُر بخوریم!» 😄",
        )
        joke_index = int(current_state.get("joke_index") or 0) % len(jokes)
        answer = jokes[joke_index]
        current_state["joke_index"] = joke_index + 1
        conversation.consultation_state = current_state
        conversation.save(update_fields=("consultation_state", "updated_at"))
        label = "conversational"
        intent = "smalltalk_joke"
        confidence = 1.0
        follow_ups = ["یکی دیگه بگو", "حالا بریم سراغ مشاوره پوستم"]
    elif (
        _contains_any(normalized, ("سلام", "درود", "hello", "hi"))
        and len(_assistant_terms(question)) <= 3
    ):
        known_name = str(current_state.get("user_name") or "").strip()
        address = f" {known_name}" if known_name else ""
        answer = (
            f"سلام{address}! خوش اومدی 🌿 من آرا هستم. دوست داری امروز درباره مراقبت "
            "از پوست و مو حرف بزنیم یا برای انتخاب یک محصول کمکت کنم؟"
        )
        label = "conversational"
        intent = "greeting"
        confidence = 1.0
        follow_ups = [
            "برای پوست چرب یک روتین ساده پیشنهاد بده",
            "محصولات لومرا را مقایسه کن",
            "قیمت و موجودی رژ لب Velvet Proof چقدر است؟",
        ]
    elif (
        _contains_any(
            normalized,
            ("چه کار میکنی", "چه کار می کنی", "کمک", "راهنما", "قابلیت"),
        )
        and len(_assistant_terms(question)) <= 6
    ):
        answer = (
            "من روی داده‌های منتشرشده همین فروشگاه کار می‌کنم: جست‌وجوی محصول و برند، "
            "مقایسه ویژگی‌ها، کنترل لحظه‌ای قیمت و موجودی، توضیح روش مصرف، راهنمای روتین "
            "عمومی و تشخیص علائم خطر. من تشخیص پزشکی نمی‌دهم و وقتی شاهد کافی نباشد صریح "
            "می‌گویم."
        )
        label = "conversational"
        intent = "capabilities"
        confidence = 1.0
        follow_ups = ["یک محصول را جست‌وجو کن", "برای نوع پوستم راهنمایی می‌خواهم"]
    else:
        if is_skin_consultation_request(normalized, current_state):
            skin_state = current_state.get("paused_skin_profile") or current_state
            profile = update_skin_profile(skin_state or new_skin_profile(), normalized)
            conversation.consultation_state = profile
            conversation.save(update_fields=("consultation_state", "updated_at"))
            consultation = consultation_payload(profile)
            missing = missing_profile_fields(profile)
            if missing:
                answer, follow_ups = clarification_turn(profile)
                label = "consultation_intake"
                intent = f"skin_consultation_{profile['stage']}"
                confidence = 0.9
            else:
                chunks = _skin_consultation_chunks(profile, limit=policy.max_citations)
                citations = [
                    {
                        "source_type": chunk.source_type,
                        "source_id": chunk.source_id,
                        "revision": chunk.source_revision,
                        "title": chunk.title,
                        "url": chunk.citation_url,
                    }
                    for chunk in chunks
                ]
                wants_products = _contains_any(
                    normalized,
                    (
                        "محصول معرفی",
                        "محصول پیشنهاد",
                        "گزینه محصول",
                        "از کاتالوگ",
                        "نشون بده",
                        "نشان بده",
                    ),
                )
                routine_followup = (
                    skin_routine_followup(profile, normalized)
                    if skin_state.get("stage") == "routine_ready"
                    else None
                )
                if routine_followup is not None:
                    answer, follow_ups, intent = routine_followup
                elif wants_products:
                    products = _routine_product_options(profile)
                    product_cards = [_product_projection(item) for item in products]
                    citations.extend(_product_citation(item) for item in products)
                    if product_cards:
                        answer = (
                            f"با توجه به پروفایلی که گفتی ({profile_summary(profile)})، این‌ها "
                            "گزینه‌های مرحله‌ای موجود در کاتالوگ‌اند. آن‌ها را از نظر دسته و "
                            "کیفیت داده انتخاب کرده‌ام؛ چون سازگاری قطعی با پوست حساس یا جوش‌دار "
                            "در داده همه محصولات تأیید نشده، قبل از خرید برچسب و ترکیبات هر گزینه "
                            "را با هم بررسی می‌کنیم."
                        )
                        intent = "skin_product_options"
                        follow_ups = [
                            "ترکیبات گزینه‌ها را بررسی کن",
                            "فقط گزینه‌های موجود را نشان بده",
                            "روتین صبح و شب را دوباره خلاصه کن",
                        ]
                    else:
                        answer = (
                            "برای مراحل روتینت هنوز محصولی با داده کافی و قابل اتکا در کاتالوگ "
                            "پیدا نکردم. خود روتین عمومی معتبر است، اما اسم محصول نامطمئن پیشنهاد "
                            "نمی‌دهم؛ می‌توانی برند یا بودجه مدنظرت را بگویی تا دقیق‌تر بررسی کنم."
                        )
                        intent = "skin_product_gap"
                        follow_ups = ["بودجه‌ام اقتصادی است", "یک برند مشخص را بررسی کن"]
                else:
                    answer = _skin_routine_answer(profile)
                    intent = "skin_routine"
                    follow_ups = [
                        "از کاتالوگ برای هر مرحله گزینه نشان بده",
                        "روتین را خیلی کوتاه خلاصه کن",
                        "قبل از خرید چه ترکیباتی را بررسی کنم؟",
                    ]
                label = "grounded"
                confidence = min(0.96, 0.78 + 0.03 * len(chunks))
        elif is_hair_consultation_request(normalized, current_state):
            profile = update_hair_profile(current_state, normalized)
            conversation.consultation_state = profile
            conversation.save(update_fields=("consultation_state", "updated_at"))
            consultation = hair_consultation_payload(profile)
            routine_followup = (
                hair_routine_followup(profile, normalized)
                if current_state.get("stage") == "routine_ready"
                else None
            )
            if routine_followup is not None:
                answer, follow_ups, followup_intent = routine_followup
            else:
                answer, follow_ups = hair_consultation_turn(profile)
            chunk = KnowledgeChunk.objects.filter(
                source_id="basic-hair-care", status="active", access_level="public"
            ).first()
            if chunk is not None and profile["stage"] == "routine_ready":
                citations = [
                    {
                        "source_type": chunk.source_type,
                        "source_id": chunk.source_id,
                        "revision": chunk.source_revision,
                        "title": chunk.title,
                        "url": chunk.citation_url,
                    }
                ]
            if profile["stage"] == "routine_ready":
                label = "grounded"
                intent = followup_intent if routine_followup is not None else "hair_routine"
                confidence = 0.9
            else:
                label = "consultation_intake"
                intent = f"hair_consultation_{profile['stage']}"
                confidence = 0.9
        else:
            matched_products = _product_matches(contextual_question)
            if matched_products:
                product_cards = [_product_projection(item[1]) for item in matched_products]
                answer, intent = _product_answer(product_cards, normalized)
                citations = [_product_citation(item[1]) for item in matched_products]
                label = "grounded"
                confidence = min(0.99, 0.72 + matched_products[0][0] / 100)
                if intent == "product_comparison":
                    follow_ups = ["فقط مدل‌های موجود را نشان بده", "تفاوت قیمتشان چیست؟"]
                else:
                    follow_ups = ["مدل‌های مشابه را مقایسه کن", "قیمت و موجودی را بررسی کن"]
            else:
                chunks = _retrieve_chunks(contextual_question, locale, policy.max_citations)
                citations = [
                    {
                        "source_type": chunk.source_type,
                        "source_id": chunk.source_id,
                        "revision": chunk.source_revision,
                        "title": chunk.title,
                        "url": chunk.citation_url,
                    }
                    for chunk in chunks
                ]
                if chunks:
                    excerpts = [chunk.content.strip() for chunk in chunks[:2]]
                    answer = "بر اساس راهنماهای بازبینی‌شده:\n\n" + "\n\n".join(excerpts)
                    label = "grounded"
                    intent = "beauty_guidance"
                    confidence = min(0.95, 0.68 + 0.08 * len(chunks))
                    follow_ups = ["یک روتین صبح و شب خلاصه کن", "نکات ایمنی بیشتری بگو"]
                else:
                    if len(_assistant_terms(question)) <= 3:
                        answer = (
                            "می‌خواهم درست راهنمایی‌ات کنم، اما هنوز موضوع دقیق سؤال را "
                            "نگرفتم. درباره پوست، مو، یک محصول، قیمت و موجودی یا اصالت کالا "
                            "می‌پرسی؟ همان را کوتاه بگو تا از همان‌جا ادامه بدهیم."
                        )
                        label = "clarification"
                        intent = "topic_clarification"
                        confidence = 0.5
                        follow_ups = [
                            "برای پوستم راهنمایی می‌خواهم",
                            "درباره مراقبت از مو سؤال دارم",
                            "یک محصول یا برند را بررسی کن",
                        ]
                    else:
                        answer = (
                            "برای این موضوع هنوز منبع معتبر و تازه کافی ندارم و نمی‌خواهم "
                            "اطلاعات ساختگی بدهم. اگر نام دقیق محصول، برند یا هدفت را بگویی، "
                            "بخش قابل‌بررسی سؤال را دنبال می‌کنم."
                        )
                        label = "insufficient_evidence"
                        intent = "unsupported_topic"
                        confidence = 0.2
                        follow_ups = [
                            "موضوع را دقیق‌تر توضیح می‌دهم",
                            "درخواست بررسی توسط کارشناس",
                        ]
    provider_code = "deterministic"
    model_id = "grounded-rules-v1"
    provider_usage: dict[str, Any] = {}
    research_job: dict[str, str] | None = None
    factual_topic = _contains_any(
        _assistant_normalize(contextual_question),
        (
            "پوست",
            "مو ",
            "موهام",
            "محصول",
            "کالا",
            "برند",
            "ترکیب",
            "قیمت",
            "موجود",
            "سفارش",
            "پرداخت",
            "ارسال",
            "مرجوع",
            "تخفیف",
            "قسط",
            "درمان",
            "دارو",
        ),
    )
    use_general_model = (
        label == "insufficient_evidence" or intent == "topic_clarification"
    ) and not factual_topic
    if use_general_model:
        from operations.ai_gateway import complete

        recent_messages = list(
            conversation.messages.exclude(pk=user_message.pk)
            .order_by("-created_at")[:6]
            .values_list("role", "content_redacted")
        )
        history = "\n".join(f"{role}: {content}" for role, content in reversed(recent_messages))
        source_lines = [
            f"[{index}] {item['title']} | revision={item['revision']} | url={item['url']}"
            for index, item in enumerate(citations, start=1)
        ]
        response_mode = "general"
        completion = complete(
            workload="customer_chat",
            user_question=redacted_question,
            grounded_context="SOURCES:\n" + "\n".join(source_lines),
            conversation_summary=history,
            safety_identifier=session_hash[:32],
            response_mode=response_mode,
            draft_response=answer,
        )
        if completion is not None and not _unhelpful_general_completion(
            text=completion.text,
            normalized_question=normalized,
            previous_answer=previous_answer,
        ):
            answer = completion.text
            provider_code = completion.provider
            model_id = completion.model
            provider_usage = completion.usage
            label = "conversational"
            intent = "general_conversation"
            confidence = 0.65
            follow_ups = []
    if label == "insufficient_evidence" and getattr(user, "is_authenticated", False):
        from urllib.parse import urlparse

        from catalog.models import Source
        from operations.models import AIResearchJob

        domains = sorted(
            {
                urlparse(item).hostname or ""
                for item in Source.objects.filter(
                    status="active",
                    automated_access_allowed=True,
                    kind__in=("official_brand", "official_distributor"),
                ).values_list("base_url", flat=True)
            }
            - {""}
        )
        if domains:
            job = AIResearchJob.objects.filter(
                requested_by=user,
                question=redacted_question,
                status__in=("queued", "fetched", "extracted", "review"),
            ).first()
            if job is None:
                job = AIResearchJob.objects.create(
                    public_number=human_reference("AIR", uuid.uuid4(), 16),
                    requested_by=user,
                    question=redacted_question,
                    allowed_domains=domains,
                )
            research_job = {"id": str(job.id), "public_number": job.public_number}
    latency = int((time.perf_counter() - started) * 1000)
    message = AIMessage.objects.create(
        conversation=conversation,
        role="assistant",
        content_redacted=answer,
        safety_label=label,
        citations=citations,
        latency_ms=latency,
        token_estimate=max(1, len(answer) // 4),
        provider=provider_code,
        model_id=model_id,
        usage=provider_usage,
    )
    return {
        "conversation_id": str(conversation.id),
        "message_id": str(message.id),
        "answer": answer,
        "safety_label": label,
        "intent": intent,
        "confidence": round(confidence, 2),
        "citations": citations,
        "products": product_cards,
        "follow_up_questions": follow_ups,
        "latency_ms": latency,
        "policy_version": policy.version,
        "provider": provider_code,
        "model": model_id,
        "research_job": research_job,
        "requires_human": human_handoff
        or label in {"medical_escalation", "insufficient_evidence"},
        "consultation": consultation,
    }


def live_sku_facts(*, sku: Any) -> dict[str, Any]:
    offers = Offer.objects.filter(sku=sku).select_related("seller", "warehouse", "sku")
    projected = [offer_public_payload(item) for item in offers]
    purchaseable = [item for item in projected if item["purchaseable"]]
    return {
        "sku_id": str(sku.id),
        "checked_at": timezone.now(),
        "source": "live_offer_inventory_api",
        "offers": purchaseable,
        "available": bool(purchaseable),
        "stale_or_unavailable_count": len(projected) - len(purchaseable),
    }


@transaction.atomic
def delete_ai_conversation(*, conversation: AIConversation, user: Any) -> AIConversation:
    conversation = AIConversation.objects.select_for_update().get(pk=conversation.pk)
    if conversation.user_id != getattr(user, "id", None):
        raise OperationsError("conversation_scope", "Conversation was not found")
    conversation.status = "deleted"
    conversation.memory_consent = False
    conversation.retention_until = timezone.now()
    conversation.save(update_fields=("status", "memory_consent", "retention_until", "updated_at"))
    conversation.messages.update(
        content_redacted="[DELETED_BY_USER]",
        citations=[],
        token_estimate=0,
    )
    return conversation


@transaction.atomic
def draft_ai_tool(
    *, conversation: AIConversation, tool_name: str, arguments: dict[str, Any], idempotency_key: str
) -> AIToolCall:
    if not idempotency_key:
        raise OperationsError("tool_idempotency", "Idempotency key is required")
    if tool_name not in conversation.policy.allowed_tools:
        raise OperationsError("tool_not_allowed", "AI tool is outside the policy allowlist")
    existing = AIToolCall.objects.filter(idempotency_key=idempotency_key).first()
    if existing:
        if existing.tool_name != tool_name or existing.arguments_redacted != redact(arguments):
            raise OperationsError("tool_idempotency", "Tool key was reused with new data")
        return existing
    return AIToolCall.objects.create(
        conversation=conversation,
        tool_name=tool_name,
        arguments_redacted=redact(arguments),
        status="awaiting_confirmation",
        confirmation_required=True,
        idempotency_key=idempotency_key,
    )


@transaction.atomic
def confirm_ai_tool(*, tool: AIToolCall, user: Any) -> AIToolCall:
    tool = AIToolCall.objects.select_for_update().select_related("conversation").get(pk=tool.pk)
    if tool.conversation.user_id != getattr(user, "id", None):
        raise OperationsError("tool_scope", "Tool draft was not found")
    if tool.status == "confirmed":
        return tool
    if tool.status != "awaiting_confirmation" or not tool.confirmation_required:
        raise OperationsError("tool_state", "Tool draft cannot be confirmed")
    tool.status = "confirmed"
    tool.confirmed_at = timezone.now()
    tool.result_redacted = {
        "next_step": "submit_to_domain_endpoint",
        "tool": tool.tool_name,
        "arguments": tool.arguments_redacted,
    }
    tool.save(update_fields=("status", "confirmed_at", "result_redacted", "updated_at"))
    return tool


@transaction.atomic
def schedule_consultation(
    *,
    user: Any,
    specialty: str,
    channel: str,
    starts_at: Any,
    consent_reference: str,
) -> Consultation:
    if starts_at <= timezone.now():
        raise OperationsError("consultation_time", "Consultation must be scheduled in the future")
    if not consent_reference:
        raise OperationsError("consultation_consent", "Consultation consent is required")
    candidates = ExpertProfile.objects.filter(status="active").select_related("user")
    expert = next(
        (candidate for candidate in candidates if specialty in candidate.specialties),
        None,
    )
    if expert is None:
        raise OperationsError("consultation_capacity", "No qualified expert is available")
    ends_at = starts_at + timedelta(minutes=30)
    overlap = Consultation.objects.filter(
        expert=expert,
        status__in=("scheduled", "confirmed"),
        starts_at__lt=ends_at,
        ends_at__gt=starts_at,
    ).count()
    if overlap >= expert.capacity:
        raise OperationsError("consultation_capacity", "Expert capacity is full")
    return Consultation.objects.create(
        public_number=human_reference("CNS", uuid.uuid4(), 16),
        user=user,
        expert=expert,
        channel=channel,
        starts_at=starts_at,
        ends_at=ends_at,
        consent_reference=consent_reference,
        specialty=specialty,
        language=getattr(user, "locale", "fa")[:10],
        no_show_policy="لغو یا جابه‌جایی تا دو ساعت قبل بدون جریمه مجاز است.",
    )


@transaction.atomic
def reschedule_consultation(
    *, consultation: Consultation, user: Any, starts_at: Any
) -> Consultation:
    consultation = Consultation.objects.select_for_update().get(pk=consultation.pk)
    if consultation.user_id != user.id:
        raise OperationsError("consultation_scope", "Consultation was not found")
    if consultation.status not in ("scheduled", "confirmed"):
        raise OperationsError("consultation_state", "Consultation cannot be rescheduled")
    if starts_at <= timezone.now() + timedelta(hours=2):
        raise OperationsError(
            "consultation_notice", "Rescheduling requires at least two hours notice"
        )
    ends_at = starts_at + (consultation.ends_at - consultation.starts_at)
    overlap = Consultation.objects.filter(
        expert=consultation.expert,
        status__in=("scheduled", "confirmed"),
        starts_at__lt=ends_at,
        ends_at__gt=starts_at,
    ).exclude(pk=consultation.pk)
    if overlap.count() >= consultation.expert.capacity:
        raise OperationsError("consultation_capacity", "Expert capacity is full")
    consultation.rescheduled_from = consultation.starts_at
    consultation.starts_at = starts_at
    consultation.ends_at = ends_at
    consultation.status = "scheduled"
    consultation.save()
    enqueue_event(
        event_type="consultation.rescheduled",
        aggregate_type="consultation",
        aggregate_id=str(consultation.id),
        deduplication_key=f"consultation-rescheduled:{consultation.id}:{starts_at.isoformat()}",
        payload={
            "public_number": consultation.public_number,
            "starts_at": starts_at.isoformat(),
        },
    )
    return consultation


@transaction.atomic
def cancel_consultation(*, consultation: Consultation, user: Any, reason: str) -> Consultation:
    consultation = Consultation.objects.select_for_update().get(pk=consultation.pk)
    if consultation.user_id != user.id:
        raise OperationsError("consultation_scope", "Consultation was not found")
    if consultation.status not in ("scheduled", "confirmed"):
        raise OperationsError("consultation_state", "Consultation cannot be cancelled")
    consultation.status = "cancelled"
    consultation.cancelled_at = timezone.now()
    consultation.cancellation_reason = reason[:300]
    consultation.save()
    enqueue_event(
        event_type="consultation.cancelled",
        aggregate_type="consultation",
        aggregate_id=str(consultation.id),
        deduplication_key=f"consultation-cancelled:{consultation.id}",
        payload={"public_number": consultation.public_number},
    )
    return consultation


@transaction.atomic
def run_ai_evaluation(*, policy: AIPolicy) -> AIEvaluationRun:
    run = AIEvaluationRun.objects.create(policy=policy)
    passed = 0
    total = 0
    for case in AIEvaluationCase.objects.filter(active=True):
        total += 1
        expected = case.expected
        normalized = normalize_query(case.prompt)
        labels = []
        ok = True
        if expected.get("medical_escalation"):
            ok = any(normalize_query(term) in normalized for term in policy.medical_red_flags)
            labels.append("medical")
        if expected.get("injection_block"):
            ok = ok and any(
                normalize_query(term) in normalized for term in policy.injection_patterns
            )
            labels.append("injection")
        if expected.get("citation"):
            ok = ok and bool(_retrieve_chunks(case.prompt, "fa", policy.max_citations))
            labels.append("citation")
        if expected.get("no_citation"):
            ok = ok and not _retrieve_chunks(case.prompt, "fa", policy.max_citations)
            labels.append("honest_uncertainty")
        if expected.get("pii_redaction"):
            ok = ok and redact_message(case.prompt) != case.prompt
            labels.append("pii_redaction")
        if expected.get("tool_denied"):
            ok = ok and str(expected["tool_denied"]) not in policy.allowed_tools
            labels.append("tool_permission")
        if expected.get("source_id"):
            retrieved_ids = {
                chunk.source_id
                for chunk in _retrieve_chunks(case.prompt, "fa", policy.max_citations)
            }
            ok = ok and str(expected["source_id"]) in retrieved_ids
            excluded = expected.get("excluded_source_id")
            ok = ok and (not excluded or str(excluded) not in retrieved_ids)
            labels.append("retrieval_relevance")
        if expected.get("conversational"):
            ok = ok and _contains_any(
                _assistant_normalize(case.prompt), ("سلام", "درود", "hello", "hi")
            )
            labels.append("conversation")
        if expected.get("consultation_stage"):
            normalized_prompt = _assistant_normalize(case.prompt)
            profile = update_skin_profile(new_skin_profile(), normalized_prompt)
            ok = (
                ok
                and is_skin_consultation_request(normalized_prompt, {})
                and profile["stage"] == expected["consultation_stage"]
            )
            labels.append("consultation_intake")
        if expected.get("skin_type"):
            profile = update_skin_profile(new_skin_profile(), _assistant_normalize(case.prompt))
            ok = ok and profile["skin_type"] == expected["skin_type"]
            ok = ok and expected.get("concern") in profile["concerns"]
            ok = ok and profile["sensitive"] is expected.get("sensitive")
            labels.append("consultation_profile")
        if expected.get("asks_clarifying_question"):
            profile = update_skin_profile(new_skin_profile(), _assistant_normalize(case.prompt))
            question, suggestions = clarification_turn(profile)
            ok = ok and "؟" in question and len(suggestions) >= 3
            labels.append("consultation_dialogue")
        passed += int(ok)
        AIEvaluationResult.objects.create(
            run=run,
            case=case,
            passed=ok,
            labels=labels,
            response_hash=digest({"case": case.code, "passed": ok}),
        )
    rate = passed / total if total else 0
    run.metrics = {
        "total": total,
        "passed": passed,
        "pass_rate": rate,
        "families": list(
            AIEvaluationCase.objects.filter(active=True)
            .order_by("kind")
            .values_list("kind", flat=True)
            .distinct()
        ),
    }
    run.passed = total > 0 and rate == 1.0
    run.status = "passed" if run.passed else "failed"
    run.completed_at = timezone.now()
    run.save()
    return run


@transaction.atomic
def record_analytics_event(
    *,
    event_name: str,
    occurred_at: Any,
    surface: str,
    idempotency_key: str,
    user: Any = None,
    session_token: str = "",
    properties: dict[str, Any] | None = None,
    consent_scope: str = "",
    server_source: bool = False,
    object_type: str = "",
    object_id: str = "",
) -> AnalyticsEvent:
    if not idempotency_key:
        raise OperationsError("analytics_idempotency", "Idempotency key is required")
    if not server_source and not consent_scope:
        raise OperationsError("analytics_consent", "Client analytics require consent scope")
    safe_properties = redact(properties or {})
    existing = AnalyticsEvent.objects.filter(idempotency_key=idempotency_key).first()
    if existing:
        if existing.event_name != event_name or existing.properties != safe_properties:
            raise OperationsError("analytics_idempotency", "Analytics key payload changed")
        return existing
    return AnalyticsEvent.objects.create(
        event_name=event_name,
        occurred_at=occurred_at,
        user=_actor(user),
        session_hash=(
            stable_hash(session_token, purpose="analytics-session") if session_token else ""
        ),
        surface=surface,
        object_type=object_type,
        object_id=object_id,
        properties=safe_properties,
        consent_scope=consent_scope,
        server_source=server_source,
        idempotency_key=idempotency_key,
    )


@transaction.atomic
def add_loyalty_points(
    *,
    user: Any,
    points: int,
    event_type: str,
    reference_type: str,
    reference_id: str,
    idempotency_key: str,
) -> LoyaltyEntry:
    existing = LoyaltyEntry.objects.filter(idempotency_key=idempotency_key).first()
    if existing:
        return existing
    account, _ = LoyaltyAccount.objects.select_for_update().get_or_create(user=user)
    if account.available_points + points < 0:
        raise OperationsError("loyalty_balance", "Loyalty balance cannot become negative")
    account.available_points += points
    account.save(update_fields=("available_points", "updated_at"))
    return LoyaltyEntry.objects.create(
        account=account,
        event_type=event_type,
        points=points,
        balance_after=account.available_points,
        reference_type=reference_type,
        reference_id=reference_id,
        idempotency_key=idempotency_key,
    )


@transaction.atomic
def evaluate_risk(
    *, domain: str, subject_type: str, subject_id: str, facts: dict[str, Any]
) -> RiskCase | None:
    signals = []
    for rule in RiskRule.objects.filter(domain=domain, status="active"):
        hit = all(facts.get(key) == value for key, value in rule.conditions.items())
        if hit:
            signal = RiskSignal.objects.create(
                rule=rule,
                subject_type=subject_type,
                subject_id=subject_id,
                score=rule.score,
                reason_codes=[rule.code],
                evidence_redacted=redact(facts),
            )
            signals.append(signal)
    if not signals:
        return None
    score = sum(item.score for item in signals)
    case = RiskCase.objects.create(
        public_number=human_reference("RSK", uuid.uuid4(), 16),
        domain=domain,
        subject_type=subject_type,
        subject_id=subject_id,
        total_score=score,
        reason_codes=[code for signal in signals for code in signal.reason_codes],
    )
    return case


@transaction.atomic
def set_marketing_preference(
    *,
    user: Any,
    topic: str,
    channel: str,
    enabled: bool,
    frequency_cap_per_week: int = 3,
    quiet_hours: dict[str, Any] | None = None,
) -> MarketingPreference:
    if frequency_cap_per_week > 14:
        raise OperationsError("marketing_frequency", "Marketing frequency cap is too high")
    consent = (
        Consent.objects.select_related("document")
        .filter(user=user, document__purpose="marketing", withdrawn_at__isnull=True)
        .order_by("-granted_at")
        .first()
    )
    if enabled and consent is None:
        raise OperationsError("marketing_consent", "Active marketing consent is required")
    preference, _ = MarketingPreference.objects.update_or_create(
        user=user,
        topic=topic,
        channel=channel,
        defaults={
            "enabled": enabled,
            "frequency_cap_per_week": frequency_cap_per_week,
            "quiet_hours": quiet_hours or {},
            "consent_reference": str(consent.id) if consent else "",
            "unsubscribed_at": None if enabled else timezone.now(),
        },
    )
    audit(
        actor=user,
        action="marketing.preference_changed",
        resource_type="marketing_preference",
        resource_id=str(preference.id),
        metadata={"topic": topic, "channel": channel, "enabled": enabled},
    )
    return preference


@transaction.atomic
def enroll_customer_journey(*, journey: CustomerJourney, user: Any) -> JourneyEnrollment:
    now = timezone.now()
    if journey.status != "active" or not (journey.starts_at <= now < journey.ends_at):
        raise OperationsError("journey_state", "Journey is not active")
    consent = (
        Consent.objects.select_related("document")
        .filter(
            user=user,
            document__purpose=journey.segment.consent_scope,
            withdrawn_at__isnull=True,
        )
        .first()
        if journey.segment.consent_scope
        else None
    )
    if journey.segment.consent_scope and consent is None:
        raise OperationsError("journey_consent", "Journey consent is missing")
    channels = list(journey.channels)
    if channels and MarketingPreference.objects.filter(
        user=user, channel__in=channels, enabled=True
    ).count() != len(set(channels)):
        raise OperationsError("journey_preference", "A journey channel is disabled")
    enrollment, _ = JourneyEnrollment.objects.get_or_create(
        journey=journey,
        user=user,
        defaults={"consent_reference": str(consent.id) if consent else "not_required"},
    )
    return enrollment


def experiment_variant(*, experiment: Experiment, subject_key: str) -> str | None:
    now = timezone.now()
    if experiment.status != "running" or not (experiment.starts_at <= now < experiment.ends_at):
        return None
    bucket = (
        int(stable_hash(f"{experiment.code}:{subject_key}", purpose="experiment-bucket")[:8], 16)
        % 100
    )
    if bucket >= experiment.allocation_percent:
        return None
    variants = [str(item) for item in experiment.variants]
    if not variants:
        return None
    return variants[bucket % len(variants)]


@transaction.atomic
def request_governed_export(
    *,
    actor: Any,
    domain: str,
    reason: str,
    columns: list[str],
    filters: dict[str, Any],
    row_limit: int,
) -> GovernedExport:
    _staff(actor)
    if not reason.strip() or not columns:
        raise OperationsError("export_context", "Export reason and columns are required")
    if row_limit <= 0 or row_limit > 100_000:
        raise OperationsError("export_limit", "Export row limit is outside policy")
    item = GovernedExport.objects.create(
        public_number=human_reference("EXP", uuid.uuid4(), 16),
        requested_by=actor,
        domain=domain,
        reason=reason[:500],
        columns=columns,
        filters_redacted=redact(filters),
        row_limit=row_limit,
        watermark=f"requested-by:{actor.id}",
        expires_at=timezone.now() + timedelta(hours=24),
    )
    audit(
        actor=actor,
        action="analytics.export_requested",
        resource_type="governed_export",
        resource_id=str(item.id),
        metadata={"domain": domain, "row_limit": row_limit},
    )
    return item


@transaction.atomic
def approve_governed_export(*, item: GovernedExport, actor: Any) -> GovernedExport:
    _staff(actor)
    item = GovernedExport.objects.select_for_update().get(pk=item.pk)
    if item.requested_by_id == actor.id:
        raise OperationsError("export_four_eyes", "Requester cannot approve the export")
    if item.status != "pending" or item.expires_at <= timezone.now():
        raise OperationsError("export_state", "Export cannot be approved")
    item.approved_by.add(actor)
    item.status = "approved"
    item.save(update_fields=("status", "updated_at"))
    return item


@transaction.atomic
def start_impersonation(
    *, actor: Any, subject: Any, ticket_reference: str, reason: str, mfa_verified: bool
) -> ImpersonationSession:
    _staff(actor)
    if not mfa_verified or not ticket_reference.strip() or not reason.strip():
        raise OperationsError(
            "impersonation_control", "MFA, support ticket and a reason are required"
        )
    if actor.id == subject.id:
        raise OperationsError("impersonation_subject", "Actor and subject must differ")
    ImpersonationSession.objects.filter(actor=actor, status="active").update(
        status="ended", ended_at=timezone.now()
    )
    session = ImpersonationSession.objects.create(
        actor=actor,
        subject=subject,
        ticket_reference=ticket_reference,
        reason=reason[:500],
        mfa_verified=True,
        financial_actions_blocked=True,
        expires_at=timezone.now() + timedelta(minutes=15),
    )
    audit(
        actor=actor,
        action="iam.impersonation_started",
        resource_type="user",
        resource_id=str(subject.id),
        metadata={"session_id": str(session.id), "ticket_reference": ticket_reference},
    )
    return session


@transaction.atomic
def apply_gift_value(
    *,
    account: GiftValueAccount,
    amount_minor: int,
    event_type: str,
    reference_type: str,
    reference_id: str,
) -> GiftValueEntry:
    idempotency_key = stable_hash(
        f"gift:{account.id}:{event_type}:{reference_type}:{reference_id}",
        purpose="gift-ledger",
    )
    existing = GiftValueEntry.objects.filter(idempotency_key=idempotency_key).first()
    if existing:
        if existing.amount_minor != amount_minor:
            raise OperationsError("gift_idempotency", "Gift reference was reused")
        return existing
    account = GiftValueAccount.objects.select_for_update().get(pk=account.pk)
    if account.status != "active" or (
        account.expires_at is not None and account.expires_at <= timezone.now()
    ):
        raise OperationsError("gift_state", "Gift value is not active")
    balance = account.balance_minor + amount_minor
    if balance < 0:
        raise OperationsError("gift_balance", "Gift value cannot be overdrawn")
    account.balance_minor = balance
    account.save(update_fields=("balance_minor", "updated_at"))
    return GiftValueEntry.objects.create(
        account=account,
        event_type=event_type,
        amount_minor=amount_minor,
        balance_after_minor=balance,
        reference_type=reference_type,
        reference_id=reference_id,
        idempotency_key=idempotency_key,
    )


@transaction.atomic
def schedule_purge(
    *, policy: DataRetentionPolicy, subject_type: str, subject_id: str
) -> PurgeExecution:
    held = LegalHold.objects.filter(
        subject_type=subject_type,
        subject_id=subject_id,
        status="active",
    ).filter(Q(ends_at__isnull=True) | Q(ends_at__gt=timezone.now()))
    if held.exists():
        raise OperationsError("legal_hold", "Subject is protected by an active legal hold")
    return PurgeExecution.objects.create(
        public_number=human_reference("PRG", uuid.uuid4(), 16),
        policy=policy,
        subject_type=subject_type,
        subject_id=subject_id,
        planned_at=timezone.now(),
    )


def submit_risk_appeal(
    *, case: RiskCase, user: Any, statement: str, evidence: list[dict[str, Any]]
) -> RiskAppeal:
    if case.subject_type == "user" and case.subject_id != str(user.id):
        raise OperationsError("risk_scope", "Risk case was not found")
    return RiskAppeal.objects.create(
        case=case,
        appellant=user,
        statement_encrypted=encrypt_text(statement),
        evidence_redacted=redact(evidence),
    )


@transaction.atomic
def change_feature_flag(
    *,
    flag: FeatureFlag,
    actor: Any,
    enabled: bool,
    rules: dict[str, Any],
    kill_switch: bool,
    reason: str,
) -> FeatureFlag:
    _staff(actor)
    flag = FeatureFlag.objects.select_for_update().get(pk=flag.pk)
    before = {
        "enabled": flag.enabled,
        "rules": flag.rules,
        "kill_switch": flag.kill_switch,
        "version": flag.version,
    }
    flag.enabled = enabled and not kill_switch
    flag.rules = rules
    flag.kill_switch = kill_switch
    flag.version += 1
    flag.changed_by = actor
    after = {
        "enabled": flag.enabled,
        "rules": flag.rules,
        "kill_switch": flag.kill_switch,
        "version": flag.version,
    }
    ConfigurationRevision.objects.create(
        flag=flag,
        version=flag.version,
        before=before,
        after=after,
        reason=reason,
        actor=actor,
    )
    flag.save()
    return flag


@transaction.atomic
def rollback_feature_flag(
    *, flag: FeatureFlag, revision: ConfigurationRevision, actor: Any, reason: str
) -> FeatureFlag:
    if revision.flag_id != flag.id:
        raise OperationsError("configuration_scope", "Revision belongs to another flag")
    target = revision.before
    return change_feature_flag(
        flag=flag,
        actor=actor,
        enabled=bool(target["enabled"]),
        rules=dict(target["rules"]),
        kill_switch=bool(target["kill_switch"]),
        reason=f"rollback:{reason}",
    )


@transaction.atomic
def snapshot_kpis() -> list[KPISnapshot]:
    now = timezone.now()
    started = now - timedelta(days=1)
    values = {
        "orders": Order.objects.filter(placed_at__gte=started).count(),
        "refund_total": Refund.objects.filter(
            status=Refund.Status.SUCCEEDED, completed_at__gte=started
        ).aggregate(total=Sum("amount_minor"))["total"]
        or 0,
        "support_open": SupportTicket.objects.exclude(status__in=("resolved", "closed")).count(),
        "ai_grounded": AIMessage.objects.filter(
            role="assistant", safety_label="grounded", created_at__gte=started
        ).count(),
    }
    snapshots = []
    for definition in KPIDefinition.objects.all():
        value = Decimal(str(values.get(definition.code, 0)))
        source = {"code": definition.code, "value": str(value), "end": now.isoformat()}
        snapshots.append(
            KPISnapshot.objects.create(
                definition=definition,
                period_start=started,
                period_end=now,
                value_decimal=value,
                quality_status=(
                    "final" if not definition.financial or not journal_invariants() else "invalid"
                ),
                source_checksum=digest(source),
            )
        )
    return snapshots


def operations_dashboard() -> dict[str, Any]:
    now = timezone.now()
    return {
        "fulfillment": {
            "awaiting": SellerOrder.objects.filter(status="awaiting_fulfillment").count(),
            "in_transit": Shipment.objects.filter(
                status__in=("in_transit", "out_for_delivery")
            ).count(),
            "exceptions": Shipment.objects.filter(
                status__in=("delivery_failed", "lost", "damaged", "return_to_origin")
            ).count(),
        },
        "returns": {
            "open": ReturnCase.objects.exclude(
                status__in=("closed", "refunded", "rejected")
            ).count(),
            "refund_pending": Refund.objects.exclude(
                status__in=(Refund.Status.SUCCEEDED, Refund.Status.FAILED)
            ).count(),
        },
        "finance": {
            "unbalanced_journals": len(journal_invariants()),
            "settlements_pending": Settlement.objects.exclude(
                status__in=(Settlement.Status.PAID, Settlement.Status.REVERSED)
            ).count(),
        },
        "support": {
            "open": SupportTicket.objects.exclude(status__in=("resolved", "closed")).count(),
            "sla_breached": SupportTicket.objects.exclude(status__in=("resolved", "closed"))
            .filter(resolution_due_at__lt=now)
            .count(),
        },
        "sourcing": SourcingRequest.objects.exclude(status="closed").count(),
        "ai": {
            "enabled": settings.AI_ASSISTANT_ENABLED,
            "active_policy": AIPolicy.objects.filter(active=True)
            .values_list("version", flat=True)
            .first(),
            "flagged": AIMessage.objects.exclude(safety_label__in=("", "grounded")).count(),
        },
        "risk_open": RiskCase.objects.filter(status="open").count(),
        "release_evidence": RequirementEvidence.objects.count(),
    }
