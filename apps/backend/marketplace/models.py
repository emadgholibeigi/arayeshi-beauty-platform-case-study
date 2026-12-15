from __future__ import annotations

import uuid
from typing import Any

from django.conf import settings
from django.db import models
from django.db.models import Q

from catalog.models import SKU, TimestampedModel
from core.crypto import decrypt_text, encrypt_text, stable_hash
from uploads.models import QuarantinedUpload


class SellerApplication(TimestampedModel):
    class LegalType(models.TextChoices):
        INDIVIDUAL = "individual", "Individual"
        COMPANY = "company", "Company"

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        SUBMITTED = "submitted", "Submitted"
        NEEDS_INFO = "needs_info", "Needs information"
        UNDER_REVIEW = "under_review", "Under review"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"
        SUSPENDED = "suspended", "Suspended"
        TERMINATED = "terminated", "Terminated"
        REVALIDATION_DUE = "revalidation_due", "Revalidation due"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    applicant = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="seller_applications", on_delete=models.PROTECT
    )
    legal_type = models.CharField(max_length=16, choices=LegalType.choices)
    display_name = models.CharField(max_length=180)
    registration_country = models.CharField(max_length=2)
    registration_number_hash = models.CharField(max_length=64, blank=True, db_index=True)
    tax_id_hash = models.CharField(max_length=64, blank=True, db_index=True)
    sensitive_payload_encrypted = models.TextField(blank=True)
    requested_scopes = models.JSONField(default=list)
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.DRAFT)
    risk_flags = models.JSONField(default=list)
    checklist = models.JSONField(default=dict)
    contract_version = models.CharField(max_length=40, blank=True)
    contract_hash = models.CharField(max_length=64, blank=True)
    contract_accepted_at = models.DateTimeField(null=True, blank=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="reviewed_seller_applications",
        on_delete=models.PROTECT,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    decision_reason = models.CharField(max_length=500, blank=True)
    corrective_action = models.CharField(max_length=500, blank=True)
    revalidation_due_at = models.DateTimeField(null=True, blank=True)
    lock_version = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ("-created_at",)
        indexes = [models.Index(fields=("status", "submitted_at"))]

    def set_sensitive_payload(self, payload: dict[str, Any]) -> None:
        import json

        registration = str(payload.get("registration_number", "")).strip()
        tax_id = str(payload.get("tax_id", "")).strip()
        self.registration_number_hash = (
            stable_hash(registration, purpose="seller-registration") if registration else ""
        )
        self.tax_id_hash = stable_hash(tax_id, purpose="seller-tax") if tax_id else ""
        self.sensitive_payload_encrypted = encrypt_text(
            json.dumps(payload, ensure_ascii=False, sort_keys=True)
        )

    def reveal_sensitive_payload(self) -> dict[str, Any]:
        import json

        return (
            json.loads(decrypt_text(self.sensitive_payload_encrypted))
            if self.sensitive_payload_encrypted
            else {}
        )


class Seller(TimestampedModel):
    class Status(models.TextChoices):
        APPROVED = "approved", "Approved"
        SUSPENDED = "suspended", "Suspended"
        REVALIDATION_DUE = "revalidation_due", "Revalidation due"
        TERMINATED = "terminated", "Terminated"

    class RiskTier(models.TextChoices):
        LOW = "low", "Low"
        MEDIUM = "medium", "Medium"
        HIGH = "high", "High"
        CRITICAL = "critical", "Critical"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    application = models.OneToOneField(
        SellerApplication, related_name="seller", on_delete=models.PROTECT
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="owned_sellers", on_delete=models.PROTECT
    )
    display_name = models.CharField(max_length=180)
    slug = models.SlugField(max_length=190, unique=True)
    legal_type = models.CharField(max_length=16, choices=SellerApplication.LegalType.choices)
    registration_country = models.CharField(max_length=2)
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.APPROVED)
    risk_tier = models.CharField(max_length=16, choices=RiskTier.choices, default=RiskTier.MEDIUM)
    commission_bps = models.PositiveSmallIntegerField(default=1000)
    authenticity_score = models.DecimalField(max_digits=5, decimal_places=2, default=100)
    service_score = models.DecimalField(max_digits=5, decimal_places=2, default=100)
    approved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="approved_sellers",
        on_delete=models.PROTECT,
    )
    approved_at = models.DateTimeField()
    valid_until = models.DateTimeField(null=True, blank=True)
    suspension_reason = models.CharField(max_length=500, blank=True)
    lock_version = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ("display_name",)
        constraints = [
            models.CheckConstraint(
                condition=Q(commission_bps__lte=10000), name="marketplace_seller_commission_bps"
            )
        ]


class SellerDocument(TimestampedModel):
    class DocumentType(models.TextChoices):
        IDENTITY = "identity", "Identity"
        REGISTRATION = "registration", "Registration"
        TAX = "tax", "Tax"
        BANK = "bank", "Bank"
        BENEFICIAL_OWNER = "beneficial_owner", "Beneficial owner"
        SOURCE_OF_GOODS = "source_of_goods", "Source of goods"
        AUTHORIZATION = "authorization", "Brand authorization"
        WAREHOUSE = "warehouse", "Warehouse"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        VERIFIED = "verified", "Verified"
        REJECTED = "rejected", "Rejected"
        EXPIRED = "expired", "Expired"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    application = models.ForeignKey(
        SellerApplication, related_name="documents", on_delete=models.PROTECT
    )
    seller = models.ForeignKey(
        Seller, null=True, blank=True, related_name="documents", on_delete=models.PROTECT
    )
    upload = models.OneToOneField(
        QuarantinedUpload, related_name="seller_document", on_delete=models.PROTECT
    )
    document_type = models.CharField(max_length=32, choices=DocumentType.choices)
    issuer = models.CharField(max_length=180, blank=True)
    reference_hash = models.CharField(max_length=64, blank=True)
    issued_at = models.DateField(null=True, blank=True)
    expires_at = models.DateField(null=True, blank=True, db_index=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    verified_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="verified_seller_documents",
        on_delete=models.PROTECT,
    )
    verified_at = models.DateTimeField(null=True, blank=True)
    rejection_reason = models.CharField(max_length=500, blank=True)

    class Meta:
        ordering = ("document_type", "-created_at")
        indexes = [models.Index(fields=("status", "expires_at"))]


class SellerContract(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller = models.ForeignKey(Seller, related_name="contracts", on_delete=models.PROTECT)
    code = models.SlugField(max_length=80)
    version = models.CharField(max_length=40)
    content_hash = models.CharField(max_length=64)
    accepted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    accepted_at = models.DateTimeField()
    valid_from = models.DateTimeField()
    valid_to = models.DateTimeField(null=True, blank=True)
    active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("seller", "code", "version"), name="marketplace_seller_contract_unique"
            )
        ]


class AuthenticityEvidence(TimestampedModel):
    class EvidenceType(models.TextChoices):
        AUTHORIZATION = "authorization", "Authorization"
        SOURCE_INVOICE = "source_invoice", "Source invoice"
        DISTRIBUTOR_CONTRACT = "distributor_contract", "Distributor contract"
        SAMPLE_INSPECTION = "sample_inspection", "Sample inspection"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        VERIFIED = "verified", "Verified"
        REJECTED = "rejected", "Rejected"
        EXPIRED = "expired", "Expired"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller = models.ForeignKey(
        Seller, related_name="authenticity_evidence", on_delete=models.PROTECT
    )
    evidence_type = models.CharField(max_length=32, choices=EvidenceType.choices)
    upload = models.ForeignKey(QuarantinedUpload, null=True, blank=True, on_delete=models.PROTECT)
    source_url = models.URLField(max_length=1000, blank=True)
    invoice_reference_hash = models.CharField(max_length=64, blank=True)
    valid_from = models.DateTimeField()
    valid_to = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="reviewed_authenticity_evidence",
        on_delete=models.PROTECT,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    review_note = models.CharField(max_length=500, blank=True)


class SellerCapability(TimestampedModel):
    class ScopeType(models.TextChoices):
        BRAND = "brand", "Brand"
        CATEGORY = "category", "Category"
        SKU = "sku", "SKU"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        ACTIVE = "active", "Active"
        SUSPENDED = "suspended", "Suspended"
        REVOKED = "revoked", "Revoked"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller = models.ForeignKey(Seller, related_name="capabilities", on_delete=models.PROTECT)
    scope_type = models.CharField(max_length=16, choices=ScopeType.choices)
    scope_id = models.UUIDField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    evidence = models.ForeignKey(
        AuthenticityEvidence, null=True, blank=True, on_delete=models.PROTECT
    )
    valid_from = models.DateTimeField()
    valid_to = models.DateTimeField(null=True, blank=True)
    approved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="approved_seller_capabilities",
        on_delete=models.PROTECT,
    )
    approved_at = models.DateTimeField(null=True, blank=True)
    decision_reason = models.CharField(max_length=500, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("seller", "scope_type", "scope_id"),
                name="marketplace_seller_capability_unique",
            )
        ]
        indexes = [models.Index(fields=("seller", "status", "valid_to"))]


class SellerMember(TimestampedModel):
    class Role(models.TextChoices):
        OWNER = "owner", "Owner"
        ADMIN = "admin", "Admin"
        STORE_MANAGER = "store_manager", "Store manager"
        ORDER = "order", "Order"
        INVENTORY = "inventory", "Inventory"
        FINANCE = "finance", "Finance"
        ANALYST = "analyst", "Analyst"
        SUPPORT = "support", "Support"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller = models.ForeignKey(Seller, related_name="members", on_delete=models.CASCADE)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="seller_memberships", on_delete=models.CASCADE
    )
    role = models.CharField(max_length=16, choices=Role.choices)
    warehouse_scopes = models.JSONField(default=list)
    active = models.BooleanField(default=True)
    accepted_at = models.DateTimeField(null=True, blank=True)
    revoked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("seller", "user"), name="marketplace_seller_member_unique"
            )
        ]


class Warehouse(TimestampedModel):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        PAUSED = "paused", "Paused"
        SUSPENDED = "suspended", "Suspended"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller = models.ForeignKey(Seller, related_name="warehouses", on_delete=models.PROTECT)
    code = models.SlugField(max_length=80)
    name = models.CharField(max_length=180)
    address_encrypted = models.TextField()
    timezone = models.CharField(max_length=64, default="Asia/Tehran")
    service_zones = models.JSONField(default=list)
    daily_capacity = models.PositiveIntegerField(default=0)
    storage_conditions = models.JSONField(default=list)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("seller", "code"), name="marketplace_warehouse_seller_code_unique"
            )
        ]
        ordering = ("seller", "code")

    def set_address(self, payload: dict[str, Any]) -> None:
        import json

        self.address_encrypted = encrypt_text(json.dumps(payload, ensure_ascii=False))

    def masked_address(self) -> str:
        return "نشانی ثبت و رمزگذاری شده" if self.address_encrypted else ""


class Offer(TimestampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        PENDING_REVIEW = "pending_review", "Pending review"
        ACTIVE = "active", "Active"
        PAUSED = "paused", "Paused"
        SUSPENDED = "suspended", "Suspended"
        REJECTED = "rejected", "Rejected"
        ARCHIVED = "archived", "Archived"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller = models.ForeignKey(Seller, related_name="offers", on_delete=models.PROTECT)
    sku = models.ForeignKey(SKU, related_name="seller_offers", on_delete=models.PROTECT)
    warehouse = models.ForeignKey(Warehouse, related_name="offers", on_delete=models.PROTECT)
    sales_channel = models.CharField(max_length=24, default="marketplace")
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.DRAFT)
    lead_time_hours = models.PositiveIntegerField(default=24)
    min_order_quantity = models.PositiveIntegerField(default=1)
    max_order_quantity = models.PositiveIntegerField(default=10)
    authenticity_policy = models.CharField(max_length=500)
    return_policy = models.CharField(max_length=500)
    warranty_text = models.CharField(max_length=300, blank=True)
    source_label = models.CharField(max_length=200)
    source_timestamp = models.DateTimeField()
    freshness_expires_at = models.DateTimeField(db_index=True)
    suspension_reason = models.CharField(max_length=500, blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="created_offers", on_delete=models.PROTECT
    )
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="reviewed_offers",
        on_delete=models.PROTECT,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    lock_version = models.PositiveIntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("seller", "sku", "warehouse", "sales_channel"),
                name="marketplace_offer_scope_unique",
            ),
            models.CheckConstraint(
                condition=Q(min_order_quantity__gte=1), name="marketplace_offer_min_quantity"
            ),
            models.CheckConstraint(
                condition=Q(max_order_quantity__gte=models.F("min_order_quantity")),
                name="marketplace_offer_max_quantity",
            ),
        ]
        indexes = [models.Index(fields=("sku", "status", "freshness_expires_at"))]


class PriceGuardrail(TimestampedModel):
    class ScopeType(models.TextChoices):
        GLOBAL = "global", "Global"
        CATEGORY = "category", "Category"
        SKU = "sku", "SKU"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    scope_type = models.CharField(max_length=16, choices=ScopeType.choices)
    scope_id = models.UUIDField(null=True, blank=True)
    currency = models.CharField(max_length=3)
    min_minor = models.PositiveBigIntegerField()
    max_minor = models.PositiveBigIntegerField()
    max_discount_bps = models.PositiveSmallIntegerField(default=5000)
    max_change_bps = models.PositiveSmallIntegerField(default=5000)
    source_label = models.CharField(max_length=200)
    active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("scope_type", "scope_id", "currency"),
                name="marketplace_price_guardrail_unique",
            ),
            models.CheckConstraint(
                condition=Q(max_minor__gte=models.F("min_minor")),
                name="marketplace_price_guardrail_range",
            ),
        ]


class OfferPrice(TimestampedModel):
    class Status(models.TextChoices):
        PENDING_REVIEW = "pending_review", "Pending review"
        SCHEDULED = "scheduled", "Scheduled"
        ACTIVE = "active", "Active"
        SUPERSEDED = "superseded", "Superseded"
        REJECTED = "rejected", "Rejected"

    class OutlierStatus(models.TextChoices):
        CLEAR = "clear", "Clear"
        REVIEW_REQUIRED = "review_required", "Review required"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    offer = models.ForeignKey(Offer, related_name="prices", on_delete=models.PROTECT)
    list_minor = models.PositiveBigIntegerField()
    sale_minor = models.PositiveBigIntegerField()
    tax_minor = models.PositiveBigIntegerField(default=0)
    currency = models.CharField(max_length=3)
    unit_quantity = models.DecimalField(max_digits=12, decimal_places=3, null=True, blank=True)
    unit_code = models.CharField(max_length=20, blank=True)
    starts_at = models.DateTimeField(db_index=True)
    ends_at = models.DateTimeField(null=True, blank=True, db_index=True)
    funding = models.CharField(max_length=24, default="seller")
    source_label = models.CharField(max_length=200)
    observed_at = models.DateTimeField()
    status = models.CharField(max_length=24, choices=Status.choices)
    outlier_status = models.CharField(
        max_length=24, choices=OutlierStatus.choices, default=OutlierStatus.CLEAR
    )
    review_note = models.CharField(max_length=500, blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="created_offer_prices", on_delete=models.PROTECT
    )
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="reviewed_offer_prices",
        on_delete=models.PROTECT,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ("-starts_at",)
        constraints = [
            models.UniqueConstraint(
                fields=("offer", "starts_at"), name="marketplace_offer_price_start_unique"
            ),
            models.CheckConstraint(
                condition=Q(sale_minor__lte=models.F("list_minor")),
                name="marketplace_offer_price_sale_lte_list",
            ),
        ]


class PriceHistory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    offer = models.ForeignKey(Offer, related_name="price_history", on_delete=models.PROTECT)
    price = models.ForeignKey(OfferPrice, on_delete=models.PROTECT)
    event_type = models.CharField(max_length=32)
    list_minor = models.PositiveBigIntegerField()
    sale_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3)
    valid_at = models.DateTimeField()
    source_label = models.CharField(max_length=200)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and PriceHistory.objects.filter(pk=self.pk).exists():
            raise ValueError("Price history is immutable")
        super().save(*args, **kwargs)

    def delete(self, *args: Any, **kwargs: Any) -> tuple[int, dict[str, int]]:
        raise ValueError("Price history cannot be deleted")


class StockItem(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    warehouse = models.ForeignKey(Warehouse, related_name="stock_items", on_delete=models.PROTECT)
    sku = models.ForeignKey(SKU, related_name="stock_items", on_delete=models.PROTECT)
    on_hand = models.PositiveIntegerField(default=0)
    reserved = models.PositiveIntegerField(default=0)
    damaged = models.PositiveIntegerField(default=0)
    safety_stock = models.PositiveIntegerField(default=0)
    reorder_point = models.PositiveIntegerField(default=0)
    version = models.PositiveIntegerField(default=1)
    source_label = models.CharField(max_length=200)
    source_timestamp = models.DateTimeField()
    freshness_expires_at = models.DateTimeField(db_index=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("warehouse", "sku"), name="marketplace_stock_item_unique"
            )
        ]
        indexes = [models.Index(fields=("sku", "freshness_expires_at"))]

    @property
    def available(self) -> int:
        return max(self.on_hand - self.reserved - self.damaged - self.safety_stock, 0)


class StockLot(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    stock_item = models.ForeignKey(StockItem, related_name="lots", on_delete=models.PROTECT)
    lot_code = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    expires_at = models.DateField(null=True, blank=True)
    storage_condition = models.CharField(max_length=200, blank=True)
    source_document = models.ForeignKey(
        QuarantinedUpload, null=True, blank=True, on_delete=models.PROTECT
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("stock_item", "lot_code"), name="marketplace_stock_lot_unique"
            )
        ]


class InventoryJournal(models.Model):
    class EventType(models.TextChoices):
        OPENING = "opening", "Opening"
        RECEIPT = "receipt", "Receipt"
        ADJUSTMENT = "adjustment", "Adjustment"
        DAMAGE = "damage", "Damage"
        TRANSFER_OUT = "transfer_out", "Transfer out"
        TRANSFER_IN = "transfer_in", "Transfer in"
        COUNT = "count", "Stock count"
        RESERVATION = "reservation", "Reservation"
        RELEASE = "release", "Release"
        CONSUME = "consume", "Consume"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    stock_item = models.ForeignKey(StockItem, related_name="journal", on_delete=models.PROTECT)
    event_type = models.CharField(max_length=24, choices=EventType.choices)
    on_hand_delta = models.IntegerField(default=0)
    reserved_delta = models.IntegerField(default=0)
    damaged_delta = models.IntegerField(default=0)
    on_hand_after = models.PositiveIntegerField()
    reserved_after = models.PositiveIntegerField()
    damaged_after = models.PositiveIntegerField()
    available_after = models.PositiveIntegerField()
    reason_code = models.CharField(max_length=60)
    reference_type = models.CharField(max_length=60)
    reference_id = models.CharField(max_length=120)
    idempotency_key = models.CharField(max_length=128)
    source_label = models.CharField(max_length=200)
    source_timestamp = models.DateTimeField()
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ("created_at",)
        constraints = [
            models.UniqueConstraint(
                fields=("stock_item", "idempotency_key"),
                name="marketplace_inventory_journal_idempotent",
            )
        ]

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and InventoryJournal.objects.filter(pk=self.pk).exists():
            raise ValueError("Inventory journal is immutable")
        super().save(*args, **kwargs)

    def delete(self, *args: Any, **kwargs: Any) -> tuple[int, dict[str, int]]:
        raise ValueError("Inventory journal cannot be deleted")


class SellerFeed(TimestampedModel):
    class Kind(models.TextChoices):
        CSV = "csv", "CSV"
        API = "api", "API"
        WEBHOOK = "webhook", "Webhook"

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        ACTIVE = "active", "Active"
        DEGRADED = "degraded", "Degraded"
        PAUSED = "paused", "Paused"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller = models.ForeignKey(Seller, related_name="feeds", on_delete=models.PROTECT)
    name = models.CharField(max_length=180)
    kind = models.CharField(max_length=16, choices=Kind.choices)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.DRAFT)
    mapping = models.JSONField(default=dict)
    credentials_reference = models.CharField(max_length=240, blank=True)
    endpoint_host = models.CharField(max_length=240, blank=True)
    freshness_sla_minutes = models.PositiveIntegerField(default=60)
    last_success_at = models.DateTimeField(null=True, blank=True)
    consecutive_failures = models.PositiveIntegerField(default=0)


class SellerFeedRun(models.Model):
    class Status(models.TextChoices):
        RUNNING = "running", "Running"
        SUCCEEDED = "succeeded", "Succeeded"
        PARTIAL = "partial", "Partial"
        FAILED = "failed", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    feed = models.ForeignKey(SellerFeed, related_name="runs", on_delete=models.PROTECT)
    idempotency_key = models.CharField(max_length=128)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.RUNNING)
    received_rows = models.PositiveIntegerField(default=0)
    applied_rows = models.PositiveIntegerField(default=0)
    gap_rows = models.PositiveIntegerField(default=0)
    error_rows = models.PositiveIntegerField(default=0)
    checksum_sha256 = models.CharField(max_length=64)
    source_timestamp = models.DateTimeField()
    errors = models.JSONField(default=list)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("feed", "idempotency_key"), name="marketplace_feed_run_idempotent"
            )
        ]
        ordering = ("-started_at",)


class CatalogOfferGap(TimestampedModel):
    class Status(models.TextChoices):
        OPEN = "open", "Open"
        TRIAGED = "triaged", "Triaged"
        RESOLVED = "resolved", "Resolved"
        REJECTED = "rejected", "Rejected"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller = models.ForeignKey(Seller, related_name="catalog_gaps", on_delete=models.PROTECT)
    feed_run = models.ForeignKey(
        SellerFeedRun, null=True, blank=True, related_name="gaps", on_delete=models.PROTECT
    )
    external_sku = models.CharField(max_length=180)
    barcode = models.CharField(max_length=120, blank=True)
    product_name = models.CharField(max_length=300)
    source_payload = models.JSONField(default=dict)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.OPEN)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    due_at = models.DateTimeField(db_index=True)
    resolution = models.CharField(max_length=500, blank=True)

    class Meta:
        ordering = ("status", "due_at")
        indexes = [models.Index(fields=("status", "due_at"))]


class SellerAppeal(TimestampedModel):
    class Status(models.TextChoices):
        OPEN = "open", "Open"
        UNDER_REVIEW = "under_review", "Under review"
        UPHELD = "upheld", "Upheld"
        OVERTURNED = "overturned", "Overturned"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    application = models.ForeignKey(
        SellerApplication, null=True, blank=True, related_name="appeals", on_delete=models.PROTECT
    )
    seller = models.ForeignKey(
        Seller, null=True, blank=True, related_name="appeals", on_delete=models.PROTECT
    )
    requester = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    reason = models.CharField(max_length=1000)
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.OPEN)
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="reviewed_seller_appeals",
        on_delete=models.PROTECT,
    )
    decision = models.CharField(max_length=1000, blank=True)
    decided_at = models.DateTimeField(null=True, blank=True)
