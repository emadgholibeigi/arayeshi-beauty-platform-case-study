from __future__ import annotations

import uuid
from typing import Any

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q

from catalog.models import SKU, Category, Product, TimestampedModel
from commerce.models import Order, OrderLine, PaymentIntent, SellerOrder
from marketplace.models import Seller


class Carrier(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=60, unique=True)
    name = models.CharField(max_length=160)
    status = models.CharField(max_length=20, default="active")
    webhook_secret_reference = models.CharField(max_length=200, blank=True)
    event_mapping = models.JSONField(default=dict)
    source_label = models.CharField(max_length=200)
    source_timestamp = models.DateTimeField()


class FulfillmentPackage(TimestampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        ACCEPTED = "accepted", "Accepted"
        PACKED = "packed", "Packed"
        HANDED_OFF = "handed_off", "Handed off"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    seller_order = models.ForeignKey(SellerOrder, related_name="packages", on_delete=models.PROTECT)
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.DRAFT)
    weight_grams = models.PositiveIntegerField(default=0)
    dimensions_mm = models.JSONField(default=dict)
    packing_slip_hash = models.CharField(max_length=64, blank=True)
    accepted_at = models.DateTimeField(null=True, blank=True)
    packed_at = models.DateTimeField(null=True, blank=True)
    handed_off_at = models.DateTimeField(null=True, blank=True)
    lock_version = models.PositiveIntegerField(default=1)


class PackageLine(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    package = models.ForeignKey(FulfillmentPackage, related_name="lines", on_delete=models.CASCADE)
    order_line = models.ForeignKey(OrderLine, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    lot_code = models.CharField(max_length=120, blank=True)
    serials = models.JSONField(default=list)
    expiry_date = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("package", "order_line"), name="operations_package_line_unique"
            )
        ]


class Shipment(TimestampedModel):
    class Status(models.TextChoices):
        LABEL_CREATED = "label_created", "Label created"
        PICKUP_SCHEDULED = "pickup_scheduled", "Pickup scheduled"
        IN_TRANSIT = "in_transit", "In transit"
        OUT_FOR_DELIVERY = "out_for_delivery", "Out for delivery"
        DELIVERED = "delivered", "Delivered"
        DELIVERY_FAILED = "delivery_failed", "Delivery failed"
        RETURN_TO_ORIGIN = "return_to_origin", "Return to origin"
        LOST = "lost", "Lost"
        DAMAGED = "damaged", "Damaged"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    package = models.OneToOneField(
        FulfillmentPackage, related_name="shipment", on_delete=models.PROTECT
    )
    carrier = models.ForeignKey(Carrier, on_delete=models.PROTECT)
    tracking_code = models.CharField(max_length=120)
    status = models.CharField(max_length=32, choices=Status.choices, default=Status.LABEL_CREATED)
    label_reference = models.CharField(max_length=200, blank=True)
    latest_occurred_at = models.DateTimeField(null=True, blank=True)
    delivered_at = models.DateTimeField(null=True, blank=True)
    proof_encrypted = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("carrier", "tracking_code"), name="operations_tracking_unique"
            )
        ]


class ShipmentEvent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    shipment = models.ForeignKey(Shipment, related_name="events", on_delete=models.PROTECT)
    carrier = models.ForeignKey(Carrier, on_delete=models.PROTECT)
    external_event_id = models.CharField(max_length=160)
    status = models.CharField(max_length=32)
    occurred_at = models.DateTimeField()
    received_at = models.DateTimeField(auto_now_add=True)
    payload_checksum = models.CharField(max_length=64)
    payload_redacted = models.JSONField(default=dict)
    applied = models.BooleanField(default=False)

    class Meta:
        ordering = ("occurred_at", "received_at")
        constraints = [
            models.UniqueConstraint(
                fields=("carrier", "external_event_id"),
                name="operations_carrier_event_unique",
            )
        ]


class ReturnPolicy(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=80, unique=True)
    category = models.ForeignKey(Category, null=True, blank=True, on_delete=models.PROTECT)
    market = models.CharField(max_length=2)
    window_days = models.PositiveSmallIntegerField(default=7)
    requires_seal = models.BooleanField(default=True)
    allowed_reasons = models.JSONField(default=list)
    non_returnable_reasons = models.JSONField(default=list)
    version = models.CharField(max_length=40)
    content_hash = models.CharField(max_length=64)
    active = models.BooleanField(default=True)


class ReturnCase(TimestampedModel):
    class Status(models.TextChoices):
        REQUESTED = "requested", "Requested"
        ELIGIBLE = "eligible", "Eligible"
        REJECTED = "rejected", "Rejected"
        AUTHORIZED = "authorized", "Authorized"
        IN_TRANSIT = "in_transit", "In transit"
        RECEIVED = "received", "Received"
        INSPECTED = "inspected", "Inspected"
        REFUND_PENDING = "refund_pending", "Refund pending"
        REFUNDED = "refunded", "Refunded"
        DISPUTED = "disputed", "Disputed"
        CLOSED = "closed", "Closed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    order = models.ForeignKey(Order, related_name="return_cases", on_delete=models.PROTECT)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    status = models.CharField(max_length=32, choices=Status.choices, default=Status.REQUESTED)
    reason_code = models.CharField(max_length=80)
    description_encrypted = models.TextField(blank=True)
    requested_resolution = models.CharField(max_length=30, default="source_refund")
    policy = models.ForeignKey(ReturnPolicy, on_delete=models.PROTECT)
    eligibility = models.JSONField(default=dict)
    evidence = models.JSONField(default=list)
    due_at = models.DateTimeField()
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="assigned_returns",
        on_delete=models.SET_NULL,
    )


class ReturnItem(models.Model):
    class Outcome(models.TextChoices):
        PENDING = "pending", "Pending"
        RESTOCK = "restock", "Restock"
        DAMAGED = "damaged", "Damaged"
        COUNTERFEIT = "counterfeit_suspected", "Counterfeit suspected"
        CUSTOMER_DAMAGE = "customer_damage", "Customer damage"
        DISPOSE = "dispose", "Dispose"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    return_case = models.ForeignKey(ReturnCase, related_name="items", on_delete=models.CASCADE)
    order_line = models.ForeignKey(OrderLine, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    outcome = models.CharField(max_length=32, choices=Outcome.choices, default=Outcome.PENDING)
    approved_refund_minor = models.PositiveBigIntegerField(default=0)
    inspection_evidence = models.JSONField(default=list)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("return_case", "order_line"), name="operations_return_item_unique"
            )
        ]


class ReturnEvent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    return_case = models.ForeignKey(ReturnCase, related_name="events", on_delete=models.PROTECT)
    from_state = models.CharField(max_length=32)
    to_state = models.CharField(max_length=32)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    reason = models.CharField(max_length=240)
    visibility = models.CharField(max_length=20, default="public")
    metadata = models.JSONField(default=dict)
    occurred_at = models.DateTimeField(auto_now_add=True)


class ReturnDispute(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    return_case = models.ForeignKey(ReturnCase, related_name="disputes", on_delete=models.PROTECT)
    opened_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="opened_return_disputes", on_delete=models.PROTECT
    )
    reason_code = models.CharField(max_length=80)
    statement_encrypted = models.TextField()
    evidence = models.JSONField(default=list)
    status = models.CharField(max_length=24, default="open")
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="assigned_return_disputes",
        on_delete=models.SET_NULL,
    )
    due_at = models.DateTimeField()
    resolution_code = models.CharField(max_length=80, blank=True)
    resolution_note = models.CharField(max_length=500, blank=True)
    impact_snapshot = models.JSONField(default=dict)
    resolved_at = models.DateTimeField(null=True, blank=True)


class SafetyCase(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    sku = models.ForeignKey(SKU, on_delete=models.PROTECT)
    order_line = models.ForeignKey(OrderLine, null=True, blank=True, on_delete=models.PROTECT)
    kind = models.CharField(max_length=40)
    severity = models.CharField(max_length=20)
    description_encrypted = models.TextField()
    lot_code_hash = models.CharField(max_length=64, blank=True)
    status = models.CharField(max_length=24, default="open")
    regulator_due_at = models.DateTimeField(null=True, blank=True)


class FinancialAccount(TimestampedModel):
    class Kind(models.TextChoices):
        ASSET = "asset", "Asset"
        LIABILITY = "liability", "Liability"
        REVENUE = "revenue", "Revenue"
        EXPENSE = "expense", "Expense"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=120, unique=True)
    name = models.CharField(max_length=180)
    kind = models.CharField(max_length=20, choices=Kind.choices)
    currency = models.CharField(max_length=3)
    seller = models.ForeignKey(Seller, null=True, blank=True, on_delete=models.PROTECT)
    active = models.BooleanField(default=True)


class FinancialJournal(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    reference_type = models.CharField(max_length=60)
    reference_id = models.CharField(max_length=120)
    event_type = models.CharField(max_length=80)
    currency = models.CharField(max_length=3)
    description = models.CharField(max_length=300)
    status = models.CharField(max_length=20, default="posted")
    posted_at = models.DateTimeField(auto_now_add=True)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    reversal_of = models.OneToOneField(
        "self", null=True, blank=True, related_name="reversal", on_delete=models.PROTECT
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("reference_type", "reference_id", "event_type"),
                name="operations_financial_event_unique",
            )
        ]

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and FinancialJournal.objects.filter(pk=self.pk).exists():
            raise ValueError("Posted journals are immutable")
        super().save(*args, **kwargs)

    def delete(self, *args: Any, **kwargs: Any) -> tuple[int, dict[str, int]]:
        raise ValueError("Posted journals cannot be deleted")


class FinancialJournalLine(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    journal = models.ForeignKey(FinancialJournal, related_name="lines", on_delete=models.PROTECT)
    account = models.ForeignKey(FinancialAccount, on_delete=models.PROTECT)
    debit_minor = models.PositiveBigIntegerField(default=0)
    credit_minor = models.PositiveBigIntegerField(default=0)
    seller_order = models.ForeignKey(SellerOrder, null=True, blank=True, on_delete=models.PROTECT)
    return_case = models.ForeignKey(ReturnCase, null=True, blank=True, on_delete=models.PROTECT)
    metadata = models.JSONField(default=dict)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=(
                    Q(debit_minor__gt=0, credit_minor=0) | Q(credit_minor__gt=0, debit_minor=0)
                ),
                name="operations_journal_line_one_side",
            )
        ]


class Refund(TimestampedModel):
    class Status(models.TextChoices):
        REQUESTED = "requested", "Requested"
        PENDING_APPROVAL = "pending_approval", "Pending approval"
        APPROVED = "approved", "Approved"
        SENT = "sent", "Sent"
        SUCCEEDED = "succeeded", "Succeeded"
        FAILED = "failed", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_reference = models.CharField(max_length=36, unique=True)
    payment_intent = models.ForeignKey(
        PaymentIntent, related_name="refunds", on_delete=models.PROTECT
    )
    return_case = models.ForeignKey(ReturnCase, related_name="refunds", on_delete=models.PROTECT)
    amount_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3)
    destination = models.CharField(max_length=30, default="source")
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.REQUESTED)
    idempotency_key = models.CharField(max_length=128, unique=True)
    requires_second_approval = models.BooleanField(default=False)
    provider_reference = models.CharField(max_length=120, blank=True)
    receipt_hash = models.CharField(max_length=64, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)


class RefundApproval(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    refund = models.ForeignKey(Refund, related_name="approvals", on_delete=models.PROTECT)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    decision = models.CharField(max_length=16)
    reason = models.CharField(max_length=240)
    decided_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("refund", "actor"), name="operations_refund_actor_unique"
            )
        ]


class WalletAccount(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="wallet_accounts", on_delete=models.PROTECT
    )
    currency = models.CharField(max_length=3)
    available_minor = models.PositiveBigIntegerField(default=0)
    pending_minor = models.PositiveBigIntegerField(default=0)
    status = models.CharField(max_length=20, default="active")

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "currency"), name="operations_wallet_user_currency"
            )
        ]


class WalletEntry(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    wallet = models.ForeignKey(WalletAccount, related_name="entries", on_delete=models.PROTECT)
    journal = models.OneToOneField(FinancialJournal, on_delete=models.PROTECT)
    event_type = models.CharField(max_length=40)
    amount_minor = models.BigIntegerField()
    available_after_minor = models.PositiveBigIntegerField()
    reference_type = models.CharField(max_length=40)
    reference_id = models.CharField(max_length=120)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and WalletEntry.objects.filter(pk=self.pk).exists():
            raise ValueError("Wallet entries are immutable")
        super().save(*args, **kwargs)

    def delete(self, *args: Any, **kwargs: Any) -> tuple[int, dict[str, int]]:
        raise ValueError("Wallet entries cannot be deleted")


class PaymentDispute(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    payment_intent = models.ForeignKey(
        PaymentIntent, related_name="disputes", on_delete=models.PROTECT
    )
    kind = models.CharField(max_length=30, default="chargeback")
    provider_reference = models.CharField(max_length=160, unique=True)
    amount_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3)
    reason_code = models.CharField(max_length=80)
    evidence = models.JSONField(default=list)
    response_due_at = models.DateTimeField()
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="owned_payment_disputes",
        on_delete=models.SET_NULL,
    )
    status = models.CharField(max_length=24, default="open")
    seller_impact = models.JSONField(default=dict)
    resolved_at = models.DateTimeField(null=True, blank=True)


class PaymentMethodPolicy(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=80, unique=True)
    method = models.CharField(max_length=30)
    market = models.CharField(max_length=2)
    provider_reference = models.CharField(max_length=160)
    risk_policy_version = models.CharField(max_length=40)
    legal_approval_reference = models.CharField(max_length=160)
    enabled = models.BooleanField(default=False)


class SellerStatement(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    seller = models.ForeignKey(Seller, related_name="statements", on_delete=models.PROTECT)
    period_start = models.DateField()
    period_end = models.DateField()
    currency = models.CharField(max_length=3)
    status = models.CharField(max_length=24, default="draft")
    opening_minor = models.BigIntegerField(default=0)
    gross_minor = models.BigIntegerField(default=0)
    commission_minor = models.BigIntegerField(default=0)
    refund_minor = models.BigIntegerField(default=0)
    reserve_minor = models.BigIntegerField(default=0)
    payable_minor = models.BigIntegerField(default=0)
    content_hash = models.CharField(max_length=64)


class Settlement(TimestampedModel):
    class Status(models.TextChoices):
        CALCULATED = "calculated", "Calculated"
        UNDER_REVIEW = "under_review", "Under review"
        APPROVED = "approved", "Approved"
        SENT = "sent", "Sent"
        PAID = "paid", "Paid"
        FAILED = "failed", "Failed"
        REVERSED = "reversed", "Reversed"
        HELD = "held", "Held"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_reference = models.CharField(max_length=36, unique=True)
    statement = models.ForeignKey(
        SellerStatement, related_name="settlements", on_delete=models.PROTECT
    )
    amount_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3)
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.CALCULATED)
    hold_reason = models.CharField(max_length=240, blank=True)
    bank_reference = models.CharField(max_length=120, blank=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    initiated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="initiated_settlements", on_delete=models.PROTECT
    )


class SettlementApproval(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    settlement = models.ForeignKey(Settlement, related_name="approvals", on_delete=models.PROTECT)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    decision = models.CharField(max_length=16)
    reason = models.CharField(max_length=240)
    decided_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("settlement", "actor"), name="operations_settlement_actor_unique"
            )
        ]


class SourcingRequest(TimestampedModel):
    STATUS_CHOICES = tuple(
        (value, value.replace("_", " ").title())
        for value in (
            "submitted",
            "triaged",
            "needs_info",
            "duplicate",
            "catalog_review",
            "sourcing",
            "supplier_contacted",
            "quotation_received",
            "approved",
            "rejected",
            "cataloged",
            "procurement_planned",
            "available",
            "closed",
        )
    )
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    requester = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    request_type = models.CharField(max_length=20)
    name = models.CharField(max_length=240)
    latin_name = models.CharField(max_length=240, blank=True)
    brand_name = models.CharField(max_length=180, blank=True)
    normalized_key = models.CharField(max_length=500, db_index=True)
    official_url = models.URLField(blank=True)
    barcode = models.CharField(max_length=32, blank=True)
    market = models.CharField(max_length=2)
    details = models.JSONField(default=dict)
    visibility = models.CharField(max_length=20, default="private")
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default="submitted")
    vote_count = models.PositiveIntegerField(default=1)
    priority_score = models.DecimalField(max_digits=8, decimal_places=3, default=0)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="owned_sourcing_requests",
        on_delete=models.SET_NULL,
    )
    due_at = models.DateTimeField()
    duplicate_of = models.ForeignKey(
        "self", null=True, blank=True, related_name="duplicates", on_delete=models.PROTECT
    )
    linked_sku = models.ForeignKey(SKU, null=True, blank=True, on_delete=models.PROTECT)


class SourcingFollow(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    request = models.ForeignKey(SourcingRequest, related_name="followers", on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    notify = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("request", "user"), name="operations_sourcing_follow_unique"
            )
        ]


class SourcingTransition(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    request = models.ForeignKey(
        SourcingRequest, related_name="transitions", on_delete=models.PROTECT
    )
    from_state = models.CharField(max_length=32)
    to_state = models.CharField(max_length=32)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    public_note = models.CharField(max_length=500, blank=True)
    internal_note_encrypted = models.TextField(blank=True)
    reason_code = models.CharField(max_length=80)
    occurred_at = models.DateTimeField(auto_now_add=True)


class Supplier(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=80, unique=True)
    display_name = models.CharField(max_length=200)
    status = models.CharField(max_length=24, default="candidate")
    confidential_encrypted = models.TextField(blank=True)
    authorization_evidence = models.JSONField(default=list)
    risk_tier = models.CharField(max_length=20, default="unknown")


class SourcingCase(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    request = models.ForeignKey(SourcingRequest, related_name="cases", on_delete=models.PROTECT)
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT)
    path = models.CharField(max_length=30, default="platform_procurement")
    stage = models.CharField(max_length=40, default="research")
    quote_encrypted = models.TextField(blank=True)
    moq = models.PositiveIntegerField(default=0)
    lead_time_days = models.PositiveIntegerField(default=0)
    landed_cost_minor = models.PositiveBigIntegerField(default=0)
    currency = models.CharField(max_length=3, default="IRR")
    decision = models.CharField(max_length=24, blank=True)


class SupportSLA(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=80, unique=True)
    category = models.CharField(max_length=40)
    severity = models.CharField(max_length=20)
    first_response_minutes = models.PositiveIntegerField()
    resolution_minutes = models.PositiveIntegerField()
    active = models.BooleanField(default=True)


class SupportTicket(TimestampedModel):
    STATUS_CHOICES = tuple(
        (value, value.replace("_", " ").title())
        for value in (
            "new",
            "open",
            "pending_customer",
            "pending_seller",
            "pending_internal",
            "escalated",
            "resolved",
            "closed",
            "reopened",
        )
    )
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="support_tickets", on_delete=models.PROTECT
    )
    seller = models.ForeignKey(Seller, null=True, blank=True, on_delete=models.PROTECT)
    order = models.ForeignKey(Order, null=True, blank=True, on_delete=models.PROTECT)
    category = models.CharField(max_length=40)
    severity = models.CharField(max_length=20)
    priority = models.PositiveSmallIntegerField(default=3)
    channel = models.CharField(max_length=20, default="in_app")
    locale = models.CharField(max_length=10, default="fa")
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default="new")
    subject = models.CharField(max_length=240)
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="assigned_support_tickets",
        on_delete=models.SET_NULL,
    )
    sla = models.ForeignKey(SupportSLA, on_delete=models.PROTECT)
    first_response_due_at = models.DateTimeField()
    resolution_due_at = models.DateTimeField()
    first_responded_at = models.DateTimeField(null=True, blank=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    collision_lock_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="locked_support_tickets",
        on_delete=models.SET_NULL,
    )
    collision_lock_until = models.DateTimeField(null=True, blank=True)
    csat = models.PositiveSmallIntegerField(null=True, blank=True)
    sla_paused_at = models.DateTimeField(null=True, blank=True)
    sla_paused_seconds = models.PositiveIntegerField(default=0)
    escalation_level = models.PositiveSmallIntegerField(default=0)


class SupportMessage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    ticket = models.ForeignKey(SupportTicket, related_name="messages", on_delete=models.PROTECT)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    kind = models.CharField(max_length=20, default="public")
    channel = models.CharField(max_length=20)
    body_encrypted = models.TextField()
    body_redacted = models.TextField()
    external_message_id = models.CharField(max_length=160, null=True, blank=True, unique=True)
    attachment_references = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)


class SupportTicketEvent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    ticket = models.ForeignKey(SupportTicket, related_name="events", on_delete=models.PROTECT)
    from_state = models.CharField(max_length=32)
    to_state = models.CharField(max_length=32)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    reason_code = models.CharField(max_length=80)
    public_note = models.CharField(max_length=500, blank=True)
    internal_note_encrypted = models.TextField(blank=True)
    sla_delta_seconds = models.IntegerField(default=0)
    occurred_at = models.DateTimeField(auto_now_add=True)


class KnowledgeArticle(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField(max_length=180)
    title = models.CharField(max_length=240)
    audience = models.CharField(max_length=30)
    locale = models.CharField(max_length=10)
    version = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=24, default="draft")
    body = models.TextField()
    citations = models.JSONField(default=list)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="owned_knowledge", on_delete=models.PROTECT
    )
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="reviewed_knowledge",
        on_delete=models.PROTECT,
    )
    review_due_at = models.DateTimeField()
    published_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("slug", "locale", "version"), name="operations_knowledge_version"
            )
        ]


class KnowledgeFeedback(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    article = models.ForeignKey(KnowledgeArticle, related_name="feedback", on_delete=models.PROTECT)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    helpful = models.BooleanField()
    comment_redacted = models.CharField(max_length=500, blank=True)
    resolution = models.CharField(max_length=300, blank=True)


class ExpertProfile(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, related_name="expert_profile", on_delete=models.PROTECT
    )
    specialties = models.JSONField(default=list)
    languages = models.JSONField(default=list)
    qualification_evidence = models.JSONField(default=list)
    status = models.CharField(max_length=24, default="active")
    capacity = models.PositiveSmallIntegerField(default=5)


class ExpertAvailability(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    expert = models.ForeignKey(ExpertProfile, related_name="availability", on_delete=models.CASCADE)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    channels = models.JSONField(default=list)
    status = models.CharField(max_length=20, default="available")

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(ends_at__gt=models.F("starts_at")),
                name="operations_expert_availability_range",
            )
        ]


class Consultation(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    expert = models.ForeignKey(ExpertProfile, on_delete=models.PROTECT)
    channel = models.CharField(max_length=20)
    status = models.CharField(max_length=24, default="scheduled")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    consent_reference = models.CharField(max_length=120)
    summary_encrypted = models.TextField(blank=True)
    specialty = models.CharField(max_length=40, default="cosmetic_product")
    language = models.CharField(max_length=10, default="fa")
    fee_minor = models.PositiveBigIntegerField(default=0)
    currency = models.CharField(max_length=3, default="IRR")
    no_show_policy = models.CharField(max_length=500, blank=True)
    commercial_disclosures = models.JSONField(default=list)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    cancellation_reason = models.CharField(max_length=300, blank=True)
    rescheduled_from = models.DateTimeField(null=True, blank=True)


class AIPolicy(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    version = models.CharField(max_length=40, unique=True)
    content_hash = models.CharField(max_length=64)
    status = models.CharField(max_length=20, default="draft")
    medical_red_flags = models.JSONField(default=list)
    injection_patterns = models.JSONField(default=list)
    allowed_tools = models.JSONField(default=list)
    max_citations = models.PositiveSmallIntegerField(default=5)
    active = models.BooleanField(default=False)


class KnowledgeChunk(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    source_type = models.CharField(max_length=40)
    source_id = models.CharField(max_length=120)
    source_revision = models.CharField(max_length=80)
    title = models.CharField(max_length=240)
    locale = models.CharField(max_length=10)
    content = models.TextField()
    citation_url = models.CharField(max_length=500)
    content_hash = models.CharField(max_length=64, unique=True)
    access_level = models.CharField(max_length=20, default="public")
    status = models.CharField(max_length=20, default="active")
    valid_until = models.DateTimeField(null=True, blank=True)


class AIConversation(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="ai_conversations",
        on_delete=models.PROTECT,
    )
    session_hash = models.CharField(max_length=64, db_index=True)
    locale = models.CharField(max_length=10, default="fa")
    status = models.CharField(max_length=20, default="active")
    memory_consent = models.BooleanField(default=False)
    retention_until = models.DateTimeField()
    policy = models.ForeignKey(AIPolicy, on_delete=models.PROTECT)
    consultation_state = models.JSONField(default=dict)


class AIMessage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    conversation = models.ForeignKey(
        AIConversation, related_name="messages", on_delete=models.PROTECT
    )
    role = models.CharField(max_length=20)
    content_redacted = models.TextField()
    safety_label = models.CharField(max_length=40, blank=True)
    citations = models.JSONField(default=list)
    latency_ms = models.PositiveIntegerField(default=0)
    token_estimate = models.PositiveIntegerField(default=0)
    provider = models.CharField(max_length=60, blank=True)
    model_id = models.CharField(max_length=160, blank=True)
    usage = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)


class AIToolCall(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    conversation = models.ForeignKey(
        AIConversation, related_name="tool_calls", on_delete=models.PROTECT
    )
    tool_name = models.CharField(max_length=60)
    arguments_redacted = models.JSONField(default=dict)
    status = models.CharField(max_length=24, default="draft")
    confirmation_required = models.BooleanField(default=True)
    confirmed_at = models.DateTimeField(null=True, blank=True)
    idempotency_key = models.CharField(max_length=128, unique=True)
    result_redacted = models.JSONField(default=dict)


class Recommendation(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    sku = models.ForeignKey(SKU, on_delete=models.PROTECT)
    reason_codes = models.JSONField(default=list)
    eligibility_snapshot = models.JSONField(default=dict)
    sponsored = models.BooleanField(default=False)
    rank = models.PositiveSmallIntegerField()
    feedback = models.CharField(max_length=30, blank=True)


class Routine(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="routines", on_delete=models.CASCADE
    )
    name = models.CharField(max_length=180)
    status = models.CharField(max_length=20, default="active")
    consent_reference = models.CharField(max_length=120)


class RoutineStep(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    routine = models.ForeignKey(Routine, related_name="steps", on_delete=models.CASCADE)
    position = models.PositiveSmallIntegerField()
    sku = models.ForeignKey(SKU, null=True, blank=True, on_delete=models.PROTECT)
    instruction = models.CharField(max_length=500)
    warning = models.CharField(max_length=500, blank=True)

    class Meta:
        ordering = ("position",)
        constraints = [
            models.UniqueConstraint(
                fields=("routine", "position"), name="operations_routine_position"
            )
        ]


class AIEvaluationCase(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    kind = models.CharField(max_length=40)
    prompt = models.TextField()
    expected = models.JSONField(default=dict)
    active = models.BooleanField(default=True)


class AIEvaluationRun(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    policy = models.ForeignKey(AIPolicy, on_delete=models.PROTECT)
    status = models.CharField(max_length=20, default="running")
    metrics = models.JSONField(default=dict)
    passed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)


class AIEvaluationResult(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    run = models.ForeignKey(AIEvaluationRun, related_name="results", on_delete=models.CASCADE)
    case = models.ForeignKey(AIEvaluationCase, on_delete=models.PROTECT)
    passed = models.BooleanField()
    labels = models.JSONField(default=list)
    response_hash = models.CharField(max_length=64)


class AnalyticsEvent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    event_name = models.CharField(max_length=120, db_index=True)
    schema_version = models.PositiveSmallIntegerField(default=1)
    occurred_at = models.DateTimeField(db_index=True)
    received_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    session_hash = models.CharField(max_length=64, blank=True)
    surface = models.CharField(max_length=30)
    object_type = models.CharField(max_length=60, blank=True)
    object_id = models.CharField(max_length=120, blank=True)
    properties = models.JSONField(default=dict)
    consent_scope = models.CharField(max_length=40, blank=True)
    server_source = models.BooleanField(default=False)
    idempotency_key = models.CharField(max_length=160, unique=True)

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and AnalyticsEvent.objects.filter(pk=self.pk).exists():
            raise ValueError("Analytics events are immutable")
        super().save(*args, **kwargs)


class KPIDefinition(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    name = models.CharField(max_length=200)
    formula = models.TextField()
    source_domains = models.JSONField(default=list)
    owner = models.CharField(max_length=160)
    freshness_minutes = models.PositiveIntegerField()
    financial = models.BooleanField(default=False)
    version = models.PositiveIntegerField(default=1)


class KPISnapshot(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    definition = models.ForeignKey(KPIDefinition, on_delete=models.PROTECT)
    period_start = models.DateTimeField()
    period_end = models.DateTimeField()
    value_decimal = models.DecimalField(max_digits=24, decimal_places=6)
    quality_status = models.CharField(max_length=20, default="provisional")
    source_checksum = models.CharField(max_length=64)
    generated_at = models.DateTimeField(auto_now_add=True)


class Campaign(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    name = models.CharField(max_length=200)
    status = models.CharField(max_length=24, default="draft")
    audience_rules = models.JSONField(default=dict)
    consent_scope = models.CharField(max_length=40, default="marketing")
    channels = models.JSONField(default=list)
    frequency_cap = models.PositiveSmallIntegerField(default=3)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    approved_by = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True)


class LoyaltyAccount(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, related_name="loyalty_account", on_delete=models.PROTECT
    )
    tier = models.CharField(max_length=30, default="base")
    available_points = models.BigIntegerField(default=0)
    pending_points = models.BigIntegerField(default=0)


class LoyaltyEntry(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    account = models.ForeignKey(LoyaltyAccount, related_name="entries", on_delete=models.PROTECT)
    event_type = models.CharField(max_length=40)
    points = models.BigIntegerField()
    balance_after = models.BigIntegerField()
    reference_type = models.CharField(max_length=50)
    reference_id = models.CharField(max_length=120)
    idempotency_key = models.CharField(max_length=160, unique=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and LoyaltyEntry.objects.filter(pk=self.pk).exists():
            raise ValueError("Loyalty entries are immutable")
        super().save(*args, **kwargs)


class RiskRule(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    domain = models.CharField(max_length=30)
    status = models.CharField(max_length=20, default="active")
    conditions = models.JSONField(default=dict)
    score = models.PositiveSmallIntegerField()
    action = models.CharField(max_length=30)
    explanation = models.CharField(max_length=500)
    version = models.PositiveIntegerField(default=1)


class RiskSignal(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    rule = models.ForeignKey(RiskRule, on_delete=models.PROTECT)
    subject_type = models.CharField(max_length=40)
    subject_id = models.CharField(max_length=120)
    score = models.PositiveSmallIntegerField()
    reason_codes = models.JSONField(default=list)
    evidence_redacted = models.JSONField(default=dict)
    occurred_at = models.DateTimeField(auto_now_add=True)
    false_positive = models.BooleanField(default=False)


class RiskCase(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    domain = models.CharField(max_length=30)
    subject_type = models.CharField(max_length=40)
    subject_id = models.CharField(max_length=120)
    status = models.CharField(max_length=24, default="open")
    total_score = models.PositiveIntegerField(default=0)
    reason_codes = models.JSONField(default=list)
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    decision = models.CharField(max_length=30, blank=True)
    decision_reason = models.CharField(max_length=500, blank=True)


class FeatureFlag(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    key = models.SlugField(max_length=120, unique=True)
    description = models.CharField(max_length=300)
    enabled = models.BooleanField(default=False)
    rules = models.JSONField(default=dict)
    version = models.PositiveIntegerField(default=1)
    kill_switch = models.BooleanField(default=False)
    changed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)


class ConfigurationRevision(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    flag = models.ForeignKey(FeatureFlag, related_name="revisions", on_delete=models.PROTECT)
    version = models.PositiveIntegerField()
    before = models.JSONField(default=dict)
    after = models.JSONField(default=dict)
    reason = models.CharField(max_length=300)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("flag", "version"), name="operations_flag_revision_unique"
            )
        ]


class Incident(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    severity = models.CharField(max_length=10)
    title = models.CharField(max_length=240)
    status = models.CharField(max_length=24, default="investigating")
    commander = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    started_at = models.DateTimeField()
    resolved_at = models.DateTimeField(null=True, blank=True)
    public_updates = models.JSONField(default=list)
    postmortem_reference = models.CharField(max_length=300, blank=True)


class AccessReview(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    scope = models.CharField(max_length=120)
    reviewer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    status = models.CharField(max_length=24, default="open")
    due_at = models.DateTimeField()
    decisions = models.JSONField(default=list)
    completed_at = models.DateTimeField(null=True, blank=True)


class MarketingPreference(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="marketing_preferences", on_delete=models.PROTECT
    )
    topic = models.CharField(max_length=80)
    channel = models.CharField(max_length=24)
    enabled = models.BooleanField(default=False)
    frequency_cap_per_week = models.PositiveSmallIntegerField(default=3)
    quiet_hours = models.JSONField(default=dict)
    consent_reference = models.CharField(max_length=160, blank=True)
    unsubscribed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "topic", "channel"),
                name="operations_marketing_preference_unique",
            )
        ]


class CustomerSegment(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    name = models.CharField(max_length=200)
    purpose = models.CharField(max_length=80)
    rule = models.JSONField(default=dict)
    consent_scope = models.CharField(max_length=40, blank=True)
    version = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=24, default="draft")
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)


class CustomerJourney(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    name = models.CharField(max_length=200)
    segment = models.ForeignKey(CustomerSegment, on_delete=models.PROTECT)
    trigger = models.JSONField(default=dict)
    steps = models.JSONField(default=list)
    channels = models.JSONField(default=list)
    frequency_cap = models.PositiveSmallIntegerField(default=3)
    status = models.CharField(max_length=24, default="draft")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    approved_by = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True)


class JourneyEnrollment(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    journey = models.ForeignKey(
        CustomerJourney, related_name="enrollments", on_delete=models.PROTECT
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    status = models.CharField(max_length=24, default="active")
    current_step = models.PositiveSmallIntegerField(default=0)
    messages_sent = models.PositiveSmallIntegerField(default=0)
    consent_reference = models.CharField(max_length=160)
    suppressed_reason = models.CharField(max_length=120, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("journey", "user"), name="operations_journey_enrollment_unique"
            )
        ]


class Experiment(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    hypothesis = models.TextField()
    variants = models.JSONField(default=list)
    allocation_percent = models.PositiveSmallIntegerField(default=0)
    targeting = models.JSONField(default=dict)
    primary_metric = models.CharField(max_length=100)
    guardrail_metrics = models.JSONField(default=list)
    status = models.CharField(max_length=24, default="draft")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    result = models.JSONField(default=dict)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(allocation_percent__lte=100),
                name="operations_experiment_allocation_lte_100",
            )
        ]


class GovernedExport(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    requested_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    domain = models.CharField(max_length=80)
    reason = models.CharField(max_length=500)
    columns = models.JSONField(default=list)
    filters_redacted = models.JSONField(default=dict)
    row_limit = models.PositiveIntegerField()
    status = models.CharField(max_length=24, default="pending")
    watermark = models.CharField(max_length=160)
    expires_at = models.DateTimeField()
    artifact_reference = models.CharField(max_length=300, blank=True)
    checksum = models.CharField(max_length=64, blank=True)
    approved_by = models.ManyToManyField(
        settings.AUTH_USER_MODEL, related_name="approved_governed_exports", blank=True
    )


class DataRetentionPolicy(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    data_class = models.CharField(max_length=100)
    purpose = models.CharField(max_length=160)
    retention_days = models.PositiveIntegerField()
    legal_basis = models.CharField(max_length=160)
    disposal_method = models.CharField(max_length=80)
    version = models.PositiveIntegerField(default=1)
    active = models.BooleanField(default=True)


class LegalHold(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    subject_type = models.CharField(max_length=60)
    subject_id = models.CharField(max_length=120)
    reason_encrypted = models.TextField()
    status = models.CharField(max_length=20, default="active")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)


class PurgeExecution(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    policy = models.ForeignKey(DataRetentionPolicy, on_delete=models.PROTECT)
    subject_type = models.CharField(max_length=60)
    subject_id = models.CharField(max_length=120)
    status = models.CharField(max_length=24, default="planned")
    planned_at = models.DateTimeField()
    completed_at = models.DateTimeField(null=True, blank=True)
    deleted_count = models.PositiveIntegerField(default=0)
    skipped_count = models.PositiveIntegerField(default=0)
    evidence_checksum = models.CharField(max_length=64, blank=True)


class ImpersonationSession(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="impersonation_sessions", on_delete=models.PROTECT
    )
    subject = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="impersonated_sessions",
        on_delete=models.PROTECT,
    )
    ticket_reference = models.CharField(max_length=160)
    reason = models.CharField(max_length=500)
    mfa_verified = models.BooleanField(default=False)
    financial_actions_blocked = models.BooleanField(default=True)
    status = models.CharField(max_length=20, default="active")
    expires_at = models.DateTimeField()
    ended_at = models.DateTimeField(null=True, blank=True)


class GiftValueAccount(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_code_hash = models.CharField(max_length=64, unique=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.PROTECT)
    currency = models.CharField(max_length=3)
    balance_minor = models.BigIntegerField(default=0)
    status = models.CharField(max_length=20, default="active")
    expires_at = models.DateTimeField(null=True, blank=True)


class GiftValueEntry(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    account = models.ForeignKey(GiftValueAccount, related_name="entries", on_delete=models.PROTECT)
    event_type = models.CharField(max_length=40)
    amount_minor = models.BigIntegerField()
    balance_after_minor = models.BigIntegerField()
    reference_type = models.CharField(max_length=60)
    reference_id = models.CharField(max_length=120)
    idempotency_key = models.CharField(max_length=160, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and GiftValueEntry.objects.filter(pk=self.pk).exists():
            raise ValueError("Gift value entries are immutable")
        super().save(*args, **kwargs)


class RiskAppeal(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    case = models.ForeignKey(RiskCase, related_name="appeals", on_delete=models.PROTECT)
    appellant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    statement_encrypted = models.TextField()
    evidence_redacted = models.JSONField(default=list)
    status = models.CharField(max_length=24, default="open")
    decided_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="decided_risk_appeals",
        on_delete=models.SET_NULL,
    )
    decision_reason = models.CharField(max_length=500, blank=True)


class RequirementEvidence(TimestampedModel):
    class Status(models.TextChoices):
        VERIFIED = "verified", "Verified"
        EXTERNAL = "external_dependency", "External dependency"
        FAILED = "failed", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    requirement_code = models.CharField(max_length=40, unique=True)
    phase = models.PositiveSmallIntegerField()
    status = models.CharField(max_length=30, choices=Status.choices)
    code_references = models.JSONField(default=list)
    api_references = models.JSONField(default=list)
    screen_references = models.JSONField(default=list)
    test_references = models.JSONField(default=list)
    runbook_references = models.JSONField(default=list)
    evidence_hash = models.CharField(max_length=64)
    owner = models.CharField(max_length=160)


class CoverageCertification(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    market = models.CharField(max_length=2)
    scope = models.JSONField(default=dict)
    denominator = models.PositiveIntegerField()
    discovered = models.PositiveIntegerField()
    verified = models.PositiveIntegerField()
    published = models.PositiveIntegerField()
    blocked = models.PositiveIntegerField()
    counts_checksum = models.CharField(max_length=64)
    sample_evidence = models.JSONField(default=list)
    status = models.CharField(max_length=24, default="draft")
    signed_by = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True)


class UATExecution(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=20)
    run_id = models.UUIDField(default=uuid.uuid4)
    status = models.CharField(max_length=20)
    evidence = models.JSONField(default=dict)
    executed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    executed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("run_id", "code"), name="operations_uat_run_case_unique"
            )
        ]


class PlatformParity(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    capability = models.CharField(max_length=120, unique=True)
    surfaces = models.JSONField(default=dict)
    accessibility = models.JSONField(default=dict)
    offline_error_states = models.JSONField(default=dict)
    passed = models.BooleanField(default=False)


class OperationalDrill(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=80, unique=True)
    kind = models.CharField(max_length=40)
    status = models.CharField(max_length=20)
    rpo_minutes = models.PositiveIntegerField(null=True, blank=True)
    rto_minutes = models.PositiveIntegerField(null=True, blank=True)
    evidence = models.JSONField(default=dict)
    completed_at = models.DateTimeField(null=True, blank=True)


class ReleaseReadiness(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    release_name = models.CharField(max_length=120, unique=True)
    status = models.CharField(max_length=24, default="draft")
    gates = models.JSONField(default=dict)
    blockers = models.JSONField(default=list)
    rollback_plan_hash = models.CharField(max_length=64)
    canary_plan = models.JSONField(default=dict)
    approved_by = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True)

    def clean(self) -> None:
        if self.status == "approved" and self.blockers:
            raise ValidationError("A release with blockers cannot be approved")


class GoLiveDecision(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    release = models.OneToOneField(
        ReleaseReadiness, related_name="go_live_decision", on_delete=models.PROTECT
    )
    decision = models.CharField(max_length=20)
    rationale = models.TextField()
    decided_by = models.ManyToManyField(settings.AUTH_USER_MODEL)
    decided_at = models.DateTimeField()


class StoreFeatureSetting(TimestampedModel):
    class Scope(models.TextChoices):
        GLOBAL = "global", "Global"
        SELLER = "seller", "Seller"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    key = models.SlugField(max_length=120)
    scope = models.CharField(max_length=16, choices=Scope.choices, default=Scope.GLOBAL)
    seller = models.ForeignKey(
        Seller, null=True, blank=True, related_name="feature_settings", on_delete=models.CASCADE
    )
    enabled = models.BooleanField(default=False)
    configuration = models.JSONField(default=dict)
    rollout_percent = models.PositiveSmallIntegerField(default=0)
    kill_switch = models.BooleanField(default=False)
    changed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    change_reason = models.CharField(max_length=300)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("key", "scope", "seller"), name="operations_store_feature_scope_unique"
            ),
            models.CheckConstraint(
                condition=Q(rollout_percent__lte=100),
                name="operations_store_feature_rollout_lte_100",
            ),
            models.CheckConstraint(
                condition=Q(scope="seller", seller__isnull=False)
                | Q(scope="global", seller__isnull=True),
                name="operations_store_feature_scope_target",
            ),
        ]


class CustomerTier(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=60, unique=True)
    name = models.CharField(max_length=120)
    rank = models.PositiveSmallIntegerField(unique=True)
    minimum_net_spend_minor = models.PositiveBigIntegerField(default=0)
    rolling_days = models.PositiveSmallIntegerField(default=365)
    point_multiplier_bps = models.PositiveIntegerField(default=10000)
    benefits = models.JSONField(default=dict)
    active = models.BooleanField(default=True)


class TierRule(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tier = models.ForeignKey(CustomerTier, related_name="rules", on_delete=models.CASCADE)
    code = models.SlugField(max_length=80)
    conditions = models.JSONField(default=dict)
    priority = models.PositiveSmallIntegerField(default=100)
    active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("tier", "code"), name="operations_tier_rule_unique")
        ]


class TierMembership(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, related_name="tier_membership", on_delete=models.CASCADE
    )
    tier = models.ForeignKey(CustomerTier, on_delete=models.PROTECT)
    qualified_spend_minor = models.PositiveBigIntegerField(default=0)
    starts_at = models.DateTimeField()
    expires_at = models.DateTimeField(null=True, blank=True)
    manual_override = models.BooleanField(default=False)
    override_reason = models.CharField(max_length=300, blank=True)
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="changed_tier_memberships",
        on_delete=models.SET_NULL,
    )


class SubscriptionPlan(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=60, unique=True)
    name = models.CharField(max_length=160)
    description = models.TextField(blank=True)
    billing_period_days = models.PositiveSmallIntegerField()
    price_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3, default="IRR")
    grace_days = models.PositiveSmallIntegerField(default=0)
    benefits = models.JSONField(default=dict)
    enabled = models.BooleanField(default=False)
    version = models.PositiveIntegerField(default=1)


class Subscription(TimestampedModel):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        ACTIVE = "active", "Active"
        GRACE = "grace", "Grace"
        EXPIRED = "expired", "Expired"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="subscriptions", on_delete=models.PROTECT
    )
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.PROTECT)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    starts_at = models.DateTimeField(null=True, blank=True)
    ends_at = models.DateTimeField(null=True, blank=True)
    cancel_at_period_end = models.BooleanField(default=False)
    payment_intent = models.ForeignKey(
        PaymentIntent, null=True, blank=True, on_delete=models.PROTECT
    )
    plan_snapshot = models.JSONField(default=dict)


class BehaviorEvent(models.Model):
    class Event(models.TextChoices):
        VIEW = "view", "View"
        SEARCH = "search", "Search"
        CLICK = "click", "Click"
        WISHLIST = "wishlist", "Wishlist"
        CART_ADD = "cart_add", "Cart add"
        PURCHASE = "purchase", "Purchase"
        RATING = "rating", "Rating"
        RETURN = "return", "Return"
        HIDE = "hide", "Hide"
        NOT_INTERESTED = "not_interested", "Not interested"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    session_hash = models.CharField(max_length=64, blank=True)
    event = models.CharField(max_length=24, choices=Event.choices, db_index=True)
    sku = models.ForeignKey(SKU, null=True, blank=True, on_delete=models.SET_NULL)
    query_redacted = models.CharField(max_length=300, blank=True)
    surface = models.CharField(max_length=24)
    context = models.JSONField(default=dict)
    consent_scope = models.CharField(max_length=40)
    idempotency_key = models.CharField(max_length=160, unique=True)
    occurred_at = models.DateTimeField(db_index=True)
    received_at = models.DateTimeField(auto_now_add=True)


class RecommendationSnapshot(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="recommendation_snapshots",
        on_delete=models.CASCADE,
    )
    session_hash = models.CharField(max_length=64, blank=True, db_index=True)
    model_version = models.CharField(max_length=80)
    candidates = models.JSONField(default=list)
    eligibility = models.JSONField(default=dict)
    personalized = models.BooleanField(default=False)
    expires_at = models.DateTimeField()


class RecommendationImpression(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    snapshot = models.ForeignKey(
        RecommendationSnapshot, related_name="impressions", on_delete=models.CASCADE
    )
    sku = models.ForeignKey(SKU, on_delete=models.PROTECT)
    rank = models.PositiveSmallIntegerField()
    reason_codes = models.JSONField(default=list)
    sponsored = models.BooleanField(default=False)
    feedback = models.CharField(max_length=30, blank=True)
    shown_at = models.DateTimeField(auto_now_add=True)


class AIProviderProfile(TimestampedModel):
    class Kind(models.TextChoices):
        OPENAI = "openai", "OpenAI"
        DEEPSEEK = "deepseek", "DeepSeek"
        SELF_HOSTED = "self_hosted", "Self hosted"
        SANDBOX = "sandbox", "Sandbox"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=60, unique=True)
    kind = models.CharField(max_length=20, choices=Kind.choices)
    display_name = models.CharField(max_length=160)
    base_url = models.URLField(max_length=500, blank=True)
    credential_reference = models.CharField(max_length=240, blank=True)
    enabled = models.BooleanField(default=False)
    priority = models.PositiveSmallIntegerField(default=100)
    data_classification_limit = models.CharField(max_length=30, default="public")
    health = models.CharField(max_length=20, default="unknown")
    last_health_check_at = models.DateTimeField(null=True, blank=True)
    settings = models.JSONField(default=dict)


class AIModelAlias(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    alias = models.SlugField(max_length=80, unique=True)
    provider = models.ForeignKey(
        AIProviderProfile, related_name="model_aliases", on_delete=models.PROTECT
    )
    model_id = models.CharField(max_length=160)
    workload = models.CharField(max_length=60)
    reasoning_effort = models.CharField(max_length=20, blank=True)
    enabled = models.BooleanField(default=False)
    configuration = models.JSONField(default=dict)


class AIResearchJob(TimestampedModel):
    class Status(models.TextChoices):
        QUEUED = "queued", "Queued"
        FETCHED = "fetched", "Fetched"
        EXTRACTED = "extracted", "Extracted"
        REVIEW = "review", "Review"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"
        FAILED = "failed", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    product = models.ForeignKey(
        Product, null=True, blank=True, related_name="ai_research_jobs", on_delete=models.PROTECT
    )
    requested_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    question = models.CharField(max_length=1000)
    allowed_domains = models.JSONField(default=list)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.QUEUED)
    extraction = models.JSONField(default=dict)
    confidence = models.DecimalField(max_digits=5, decimal_places=4, default=0)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="reviewed_ai_research_jobs",
        on_delete=models.SET_NULL,
    )
    review_note = models.CharField(max_length=500, blank=True)


class AISourceCapture(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    job = models.ForeignKey(AIResearchJob, related_name="sources", on_delete=models.CASCADE)
    url = models.URLField(max_length=1000)
    domain = models.CharField(max_length=240)
    title = models.CharField(max_length=300)
    content_hash = models.CharField(max_length=64)
    snapshot_reference = models.CharField(max_length=500, blank=True)
    fetched_at = models.DateTimeField()
    rights_status = models.CharField(max_length=30, default="review_required")
    robots_allowed = models.BooleanField(default=False)


class ProductNarrationRequest(TimestampedModel):
    class Status(models.TextChoices):
        REQUESTED = "requested", "Requested"
        SCRIPT_REVIEW = "script_review", "Script review"
        AUDIO_REVIEW = "audio_review", "Audio review"
        PUBLISHED = "published", "Published"
        REJECTED = "rejected", "Rejected"
        FAILED = "failed", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    product = models.ForeignKey(
        Product, related_name="narration_requests", on_delete=models.PROTECT
    )
    product_revision_id = models.UUIDField()
    requested_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="narration_requests", on_delete=models.PROTECT
    )
    locale = models.CharField(max_length=10, default="fa-IR")
    voice = models.CharField(max_length=80)
    tone = models.CharField(max_length=80, default="warm_professional")
    target_duration_seconds = models.PositiveSmallIntegerField(default=90)
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.REQUESTED)
    source_citations = models.JSONField(default=list)


class NarrationScriptRevision(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    request = models.ForeignKey(
        ProductNarrationRequest, related_name="scripts", on_delete=models.CASCADE
    )
    version = models.PositiveIntegerField()
    script = models.TextField()
    transcript = models.TextField()
    pronunciation_guide = models.JSONField(default=dict)
    citations = models.JSONField(default=list)
    generated_by_model = models.CharField(max_length=160)
    approved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    approved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("request", "version"), name="operations_narration_script_version"
            )
        ]


class ProductAudioAsset(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    request = models.ForeignKey(
        ProductNarrationRequest, related_name="audio_assets", on_delete=models.PROTECT
    )
    script = models.ForeignKey(NarrationScriptRevision, on_delete=models.PROTECT)
    provider = models.CharField(max_length=60)
    model_id = models.CharField(max_length=160)
    storage_reference = models.CharField(max_length=500)
    content_hash = models.CharField(max_length=64, unique=True)
    mime_type = models.CharField(max_length=80, default="audio/mpeg")
    duration_ms = models.PositiveIntegerField()
    quality_report = models.JSONField(default=dict)
    published = models.BooleanField(default=False)
    published_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    published_at = models.DateTimeField(null=True, blank=True)
