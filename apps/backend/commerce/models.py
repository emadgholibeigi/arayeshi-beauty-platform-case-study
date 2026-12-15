from __future__ import annotations

import uuid
from typing import Any, cast

from django.conf import settings
from django.db import models
from django.db.models import Q

from catalog.models import SKU, TimestampedModel
from core.crypto import decrypt_text, encrypt_text
from marketplace.models import Offer, Seller, StockItem, Warehouse


class ShippingZone(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=80, unique=True)
    name = models.CharField(max_length=180)
    country_code = models.CharField(max_length=2)
    region_codes = models.JSONField(default=list)
    excluded_region_codes = models.JSONField(default=list)
    postal_prefixes = models.JSONField(default=list)
    active = models.BooleanField(default=True)
    source_label = models.CharField(max_length=200)
    source_timestamp = models.DateTimeField()

    class Meta:
        ordering = ("country_code", "code")


class ShippingService(TimestampedModel):
    class Kind(models.TextChoices):
        DELIVERY = "delivery", "Delivery"
        EXPRESS = "express", "Express"
        PICKUP = "pickup", "Pickup"

    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        PAUSED = "paused", "Paused"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=80, unique=True)
    name = models.CharField(max_length=180)
    provider = models.CharField(max_length=80)
    kind = models.CharField(max_length=16, choices=Kind.choices)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)
    minimum_hours = models.PositiveIntegerField()
    maximum_hours = models.PositiveIntegerField()
    supports_fragile = models.BooleanField(default=True)
    supports_temperature_control = models.BooleanField(default=False)
    source_label = models.CharField(max_length=200)
    source_timestamp = models.DateTimeField()

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(maximum_hours__gte=models.F("minimum_hours")),
                name="commerce_shipping_hours_ordered",
            )
        ]


class ShippingRate(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    service = models.ForeignKey(ShippingService, related_name="rates", on_delete=models.PROTECT)
    zone = models.ForeignKey(ShippingZone, related_name="rates", on_delete=models.PROTECT)
    seller = models.ForeignKey(
        Seller, null=True, blank=True, related_name="shipping_rates", on_delete=models.PROTECT
    )
    currency = models.CharField(max_length=3)
    base_minor = models.PositiveBigIntegerField()
    per_item_minor = models.PositiveBigIntegerField(default=0)
    free_above_minor = models.PositiveBigIntegerField(null=True, blank=True)
    cutoff_hour_local = models.PositiveSmallIntegerField(default=16)
    weekday_mask = models.CharField(max_length=7, default="1111100")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField(null=True, blank=True)
    active = models.BooleanField(default=True)
    source_label = models.CharField(max_length=200)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("service", "zone", "seller", "currency", "starts_at"),
                name="commerce_shipping_rate_unique",
            ),
            models.CheckConstraint(
                condition=Q(cutoff_hour_local__lte=23), name="commerce_shipping_cutoff_hour"
            ),
        ]


class PickupPoint(TimestampedModel):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        PAUSED = "paused", "Paused"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    name = models.CharField(max_length=180)
    seller = models.ForeignKey(
        Seller, null=True, blank=True, related_name="pickup_points", on_delete=models.PROTECT
    )
    zone = models.ForeignKey(ShippingZone, related_name="pickup_points", on_delete=models.PROTECT)
    address_encrypted = models.TextField()
    city = models.CharField(max_length=100)
    hours = models.JSONField(default=dict)
    daily_capacity = models.PositiveIntegerField(default=100)
    hold_hours = models.PositiveIntegerField(default=72)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)

    def set_address(self, value: dict[str, Any]) -> None:
        import json

        self.address_encrypted = encrypt_text(json.dumps(value, ensure_ascii=False, sort_keys=True))

    def address(self) -> dict[str, Any]:
        import json

        return cast(dict[str, Any], json.loads(decrypt_text(self.address_encrypted)))


class Promotion(TimestampedModel):
    class Scope(models.TextChoices):
        ITEM = "item", "Item"
        ORDER = "order", "Order"
        SHIPPING = "shipping", "Shipping"

    class ValueType(models.TextChoices):
        PERCENT = "percent", "Percent"
        FIXED = "fixed", "Fixed"

    class Funding(models.TextChoices):
        PLATFORM = "platform", "Platform"
        SELLER = "seller", "Seller"
        SHARED = "shared", "Shared"

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        ACTIVE = "active", "Active"
        PAUSED = "paused", "Paused"
        EXPIRED = "expired", "Expired"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    name = models.CharField(max_length=180)
    coupon_code_hash = models.CharField(max_length=64, unique=True, null=True, blank=True)
    scope = models.CharField(max_length=16, choices=Scope.choices)
    value_type = models.CharField(max_length=16, choices=ValueType.choices)
    value = models.PositiveBigIntegerField()
    max_discount_minor = models.PositiveBigIntegerField(null=True, blank=True)
    minimum_subtotal_minor = models.PositiveBigIntegerField(default=0)
    currency = models.CharField(max_length=3)
    funding = models.CharField(max_length=16, choices=Funding.choices)
    funding_split = models.JSONField(default=dict)
    rules = models.JSONField(default=dict)
    priority = models.PositiveSmallIntegerField(default=100)
    stackable = models.BooleanField(default=False)
    usage_limit = models.PositiveIntegerField(null=True, blank=True)
    per_user_limit = models.PositiveSmallIntegerField(default=1)
    budget_minor = models.PositiveBigIntegerField(null=True, blank=True)
    consumed_budget_minor = models.PositiveBigIntegerField(default=0)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.DRAFT)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="created_promotions", on_delete=models.PROTECT
    )
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="reviewed_promotions",
        on_delete=models.PROTECT,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)


class BundleDefinition(TimestampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        ACTIVE = "active", "Active"
        PAUSED = "paused", "Paused"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    name = models.CharField(max_length=180)
    components = models.JSONField(default=list)
    discount_bps = models.PositiveSmallIntegerField(default=0)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.DRAFT)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField(null=True, blank=True)
    source_label = models.CharField(max_length=200)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(discount_bps__lte=10000), name="commerce_bundle_discount_bps"
            )
        ]


class SampleRule(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    gift_offer = models.ForeignKey(Offer, related_name="sample_rules", on_delete=models.PROTECT)
    minimum_subtotal_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3)
    quantity = models.PositiveSmallIntegerField(default=1)
    rules = models.JSONField(default=dict)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField(null=True, blank=True)
    active = models.BooleanField(default=True)
    source_label = models.CharField(max_length=200)


class GiftWrapOption(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=80, unique=True)
    name = models.CharField(max_length=160)
    amount_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3)
    active = models.BooleanField(default=True)
    source_label = models.CharField(max_length=200)


class PreorderCampaign(TimestampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        ACTIVE = "active", "Active"
        PAUSED = "paused", "Paused"
        CLOSED = "closed", "Closed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    offer = models.OneToOneField(Offer, related_name="preorder_campaign", on_delete=models.PROTECT)
    capacity = models.PositiveIntegerField()
    reserved = models.PositiveIntegerField(default=0)
    promised_from = models.DateField()
    promised_until = models.DateField()
    payment_policy = models.CharField(max_length=40, default="capture_now")
    cancellation_policy = models.CharField(max_length=500)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.DRAFT)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(reserved__lte=models.F("capacity")),
                name="commerce_preorder_capacity",
            ),
            models.CheckConstraint(
                condition=Q(promised_until__gte=models.F("promised_from")),
                name="commerce_preorder_window",
            ),
        ]


class WaitlistEntry(TimestampedModel):
    class Status(models.TextChoices):
        WAITING = "waiting", "Waiting"
        NOTIFIED = "notified", "Notified"
        CONVERTED = "converted", "Converted"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="waitlist", on_delete=models.CASCADE
    )
    sku = models.ForeignKey(SKU, related_name="waitlist_entries", on_delete=models.PROTECT)
    market = models.CharField(max_length=2)
    consent = models.ForeignKey("iam.Consent", on_delete=models.PROTECT)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.WAITING)
    priority_at = models.DateTimeField(auto_now_add=True)
    notified_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "sku", "market"), name="commerce_waitlist_unique"
            )
        ]
        ordering = ("priority_at",)


class Cart(TimestampedModel):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        CONVERTED = "converted", "Converted"
        EXPIRED = "expired", "Expired"
        ABANDONED = "abandoned", "Abandoned"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="carts",
        on_delete=models.CASCADE,
    )
    guest_token_hash = models.CharField(max_length=64, null=True, blank=True, unique=True)
    currency = models.CharField(max_length=3, default="IRR")
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)
    expires_at = models.DateTimeField(db_index=True)
    version = models.PositiveIntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "currency"),
                condition=Q(status="active", user__isnull=False),
                name="commerce_user_active_cart_unique",
            )
        ]
        indexes = [models.Index(fields=("status", "expires_at"))]


class CartLine(TimestampedModel):
    class FulfillmentMode(models.TextChoices):
        REGULAR = "regular", "Regular"
        PREORDER = "preorder", "Preorder"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    cart = models.ForeignKey(Cart, related_name="lines", on_delete=models.CASCADE)
    offer = models.ForeignKey(Offer, related_name="cart_lines", on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    fulfillment_mode = models.CharField(
        max_length=16, choices=FulfillmentMode.choices, default=FulfillmentMode.REGULAR
    )
    bundle = models.ForeignKey(
        BundleDefinition, null=True, blank=True, related_name="cart_lines", on_delete=models.PROTECT
    )
    bundle_group = models.UUIDField(null=True, blank=True)
    selected_snapshot = models.JSONField(default=dict)
    version = models.PositiveIntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("cart", "offer", "fulfillment_mode", "bundle_group"),
                name="commerce_cart_line_selection_unique",
            ),
            models.CheckConstraint(
                condition=Q(quantity__gte=1), name="commerce_cart_line_quantity"
            ),
        ]


class CheckoutSession(TimestampedModel):
    class Status(models.TextChoices):
        QUOTED = "quoted", "Quoted"
        PAYMENT_PENDING = "payment_pending", "Payment pending"
        COMPLETED = "completed", "Completed"
        EXPIRED = "expired", "Expired"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    cart = models.ForeignKey(Cart, related_name="checkouts", on_delete=models.PROTECT)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="checkout_sessions",
        on_delete=models.PROTECT,
    )
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.QUOTED)
    currency = models.CharField(max_length=3)
    quote_version = models.PositiveIntegerField(default=1)
    calculation_version = models.CharField(max_length=40, default="phase5-v1")
    idempotency_key = models.CharField(max_length=128)
    request_hash = models.CharField(max_length=64)
    address_encrypted = models.TextField()
    country_code = models.CharField(max_length=2)
    region_code = models.CharField(max_length=80, blank=True)
    city = models.CharField(max_length=100)
    shipping_selections = models.JSONField(default=dict)
    change_set = models.JSONField(default=list)
    changes_accepted = models.BooleanField(default=False)
    subtotal_minor = models.PositiveBigIntegerField(default=0)
    item_discount_minor = models.PositiveBigIntegerField(default=0)
    order_discount_minor = models.PositiveBigIntegerField(default=0)
    shipping_minor = models.PositiveBigIntegerField(default=0)
    shipping_discount_minor = models.PositiveBigIntegerField(default=0)
    tax_minor = models.PositiveBigIntegerField(default=0)
    gift_wrap_minor = models.PositiveBigIntegerField(default=0)
    total_minor = models.PositiveBigIntegerField(default=0)
    expires_at = models.DateTimeField(db_index=True)
    confirmed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("cart", "idempotency_key"), name="commerce_checkout_idempotent"
            )
        ]
        ordering = ("-created_at",)

    def set_address(self, value: dict[str, Any]) -> None:
        import json

        self.address_encrypted = encrypt_text(json.dumps(value, ensure_ascii=False, sort_keys=True))

    def address(self) -> dict[str, Any]:
        import json

        return cast(dict[str, Any], json.loads(decrypt_text(self.address_encrypted)))


class CheckoutLine(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    checkout = models.ForeignKey(CheckoutSession, related_name="lines", on_delete=models.PROTECT)
    cart_line = models.ForeignKey(CartLine, null=True, blank=True, on_delete=models.PROTECT)
    offer = models.ForeignKey(Offer, related_name="checkout_lines", on_delete=models.PROTECT)
    seller = models.ForeignKey(Seller, related_name="checkout_lines", on_delete=models.PROTECT)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT)
    sku = models.ForeignKey(SKU, related_name="checkout_lines", on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    is_sample = models.BooleanField(default=False)
    fulfillment_mode = models.CharField(max_length=16, default="regular")
    preorder_campaign = models.ForeignKey(
        PreorderCampaign, null=True, blank=True, on_delete=models.PROTECT
    )
    unit_list_minor = models.PositiveBigIntegerField()
    unit_sale_minor = models.PositiveBigIntegerField()
    item_discount_minor = models.PositiveBigIntegerField(default=0)
    order_discount_minor = models.PositiveBigIntegerField(default=0)
    tax_minor = models.PositiveBigIntegerField(default=0)
    shipping_share_minor = models.PositiveBigIntegerField(default=0)
    total_minor = models.PositiveBigIntegerField()
    product_snapshot = models.JSONField(default=dict)
    offer_snapshot = models.JSONField(default=dict)
    price_components = models.JSONField(default=list)

    class Meta:
        ordering = ("seller_id", "id")


class PriceComponent(models.Model):
    class Kind(models.TextChoices):
        BASE = "base", "Base"
        ITEM_DISCOUNT = "item_discount", "Item discount"
        ORDER_DISCOUNT = "order_discount", "Order discount"
        SHIPPING = "shipping", "Shipping"
        SHIPPING_DISCOUNT = "shipping_discount", "Shipping discount"
        TAX = "tax", "Tax"
        GIFT_WRAP = "gift_wrap", "Gift wrap"
        ROUNDING = "rounding", "Rounding"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    checkout = models.ForeignKey(
        CheckoutSession, related_name="components", on_delete=models.PROTECT
    )
    line = models.ForeignKey(
        CheckoutLine, null=True, blank=True, related_name="components", on_delete=models.PROTECT
    )
    parent = models.ForeignKey(
        "self", null=True, blank=True, related_name="children", on_delete=models.PROTECT
    )
    kind = models.CharField(max_length=24, choices=Kind.choices)
    code = models.CharField(max_length=100)
    amount_minor = models.BigIntegerField()
    currency = models.CharField(max_length=3)
    funding = models.CharField(max_length=20, blank=True)
    rule_version = models.CharField(max_length=40)
    explanation = models.CharField(max_length=300)
    metadata = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)


class InventoryReservation(TimestampedModel):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        CONSUMED = "consumed", "Consumed"
        RELEASED = "released", "Released"
        EXPIRED = "expired", "Expired"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    checkout = models.ForeignKey(
        CheckoutSession, related_name="inventory_reservations", on_delete=models.PROTECT
    )
    stock_item = models.ForeignKey(
        StockItem, related_name="checkout_reservations", on_delete=models.PROTECT
    )
    quantity = models.PositiveIntegerField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)
    expires_at = models.DateTimeField(db_index=True)
    idempotency_key = models.CharField(max_length=128)
    consumed_at = models.DateTimeField(null=True, blank=True)
    released_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("checkout", "stock_item"), name="commerce_inventory_reservation_unique"
            )
        ]
        indexes = [models.Index(fields=("status", "expires_at"))]


class PreorderReservation(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    checkout = models.ForeignKey(
        CheckoutSession, related_name="preorder_reservations", on_delete=models.PROTECT
    )
    campaign = models.ForeignKey(
        PreorderCampaign, related_name="reservations", on_delete=models.PROTECT
    )
    quantity = models.PositiveIntegerField()
    status = models.CharField(max_length=16, default="active")
    expires_at = models.DateTimeField(db_index=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("checkout", "campaign"), name="commerce_preorder_reservation_unique"
            )
        ]


class CheckoutConsent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    checkout = models.ForeignKey(CheckoutSession, related_name="consents", on_delete=models.PROTECT)
    purpose = models.CharField(max_length=80)
    document_version = models.CharField(max_length=40)
    content_hash = models.CharField(max_length=64)
    granted_at = models.DateTimeField()
    evidence = models.JSONField(default=dict)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("checkout", "purpose"), name="commerce_checkout_consent_unique"
            )
        ]


class GiftInstruction(TimestampedModel):
    checkout = models.OneToOneField(
        CheckoutSession, related_name="gift_instruction", on_delete=models.PROTECT
    )
    wrap_option = models.ForeignKey(GiftWrapOption, null=True, blank=True, on_delete=models.PROTECT)
    recipient_encrypted = models.TextField(blank=True)
    message_encrypted = models.TextField(blank=True)
    hide_price = models.BooleanField(default=True)

    def set_private(self, recipient: str, message: str) -> None:
        self.recipient_encrypted = encrypt_text(recipient) if recipient else ""
        self.message_encrypted = encrypt_text(message) if message else ""

    def private(self) -> dict[str, str]:
        return {
            "recipient": decrypt_text(self.recipient_encrypted) if self.recipient_encrypted else "",
            "message": decrypt_text(self.message_encrypted) if self.message_encrypted else "",
        }


class CheckoutEvent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    checkout = models.ForeignKey(CheckoutSession, related_name="events", on_delete=models.PROTECT)
    event_type = models.CharField(max_length=60)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    reason = models.CharField(max_length=300, blank=True)
    metadata = models.JSONField(default=dict)
    occurred_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("occurred_at",)

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and CheckoutEvent.objects.filter(pk=self.pk).exists():
            raise ValueError("Checkout events are immutable")
        super().save(*args, **kwargs)


class PaymentIntent(TimestampedModel):
    class Status(models.TextChoices):
        INITIATED = "initiated", "Initiated"
        PENDING = "pending", "Pending"
        AUTHORIZED = "authorized", "Authorized"
        CAPTURED = "captured", "Captured"
        FAILED = "failed", "Failed"
        CANCELLED = "cancelled", "Cancelled"
        UNKNOWN = "unknown", "Unknown"
        PARTIALLY_REFUNDED = "partially_refunded", "Partially refunded"
        REFUNDED = "refunded", "Refunded"
        DISPUTED = "disputed", "Disputed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_reference = models.CharField(max_length=40, unique=True)
    checkout = models.ForeignKey(
        CheckoutSession, related_name="payment_intents", on_delete=models.PROTECT
    )
    order = models.OneToOneField(
        "Order", null=True, blank=True, related_name="payment_intent", on_delete=models.PROTECT
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="payment_intents",
        on_delete=models.PROTECT,
    )
    provider = models.CharField(max_length=40)
    amount_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3)
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.INITIATED)
    idempotency_key = models.CharField(max_length=128)
    request_hash = models.CharField(max_length=64)
    expires_at = models.DateTimeField()
    captured_at = models.DateTimeField(null=True, blank=True)
    failure_code = models.CharField(max_length=80, blank=True)
    lock_version = models.PositiveIntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("checkout", "idempotency_key"), name="commerce_payment_intent_idempotent"
            )
        ]


class PaymentAttempt(models.Model):
    class Status(models.TextChoices):
        CREATED = "created", "Created"
        REDIRECTED = "redirected", "Redirected"
        PENDING = "pending", "Pending"
        VERIFIED = "verified", "Verified"
        FAILED = "failed", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    intent = models.ForeignKey(PaymentIntent, related_name="attempts", on_delete=models.PROTECT)
    sequence = models.PositiveSmallIntegerField()
    provider_reference = models.CharField(max_length=120, unique=True)
    public_token_hash = models.CharField(max_length=64, unique=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.CREATED)
    requested_at = models.DateTimeField(auto_now_add=True)
    verified_at = models.DateTimeField(null=True, blank=True)
    failure_code = models.CharField(max_length=80, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("intent", "sequence"), name="commerce_payment_attempt_sequence"
            )
        ]
        ordering = ("-sequence",)


class WebhookInbox(models.Model):
    class Status(models.TextChoices):
        RECEIVED = "received", "Received"
        PROCESSED = "processed", "Processed"
        REJECTED = "rejected", "Rejected"
        FAILED = "failed", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    provider = models.CharField(max_length=40)
    external_event_id = models.CharField(max_length=160)
    signature_status = models.CharField(max_length=16)
    payload_checksum = models.CharField(max_length=64)
    payload_redacted = models.JSONField(default=dict)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.RECEIVED)
    received_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    error_code = models.CharField(max_length=100, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("provider", "external_event_id"), name="commerce_webhook_dedupe"
            )
        ]


class Order(TimestampedModel):
    class Status(models.TextChoices):
        CONFIRMED = "confirmed", "Confirmed"
        PARTIALLY_PROCESSING = "partially_processing", "Partially processing"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=32, unique=True)
    checkout = models.OneToOneField(CheckoutSession, related_name="order", on_delete=models.PROTECT)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="orders",
        on_delete=models.PROTECT,
    )
    guest_access_hash = models.CharField(max_length=64, blank=True, db_index=True)
    currency = models.CharField(max_length=3)
    subtotal_minor = models.PositiveBigIntegerField()
    discount_minor = models.PositiveBigIntegerField()
    shipping_minor = models.PositiveBigIntegerField()
    tax_minor = models.PositiveBigIntegerField()
    total_minor = models.PositiveBigIntegerField()
    totals_snapshot = models.JSONField(default=dict)
    address_snapshot_encrypted = models.TextField()
    status = models.CharField(max_length=32, choices=Status.choices, default=Status.CONFIRMED)
    placed_at = models.DateTimeField()

    class Meta:
        ordering = ("-placed_at",)


class SellerOrder(TimestampedModel):
    class Status(models.TextChoices):
        CONFIRMED = "confirmed", "Confirmed"
        AWAITING_FULFILLMENT = "awaiting_fulfillment", "Awaiting fulfillment"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    order = models.ForeignKey(Order, related_name="seller_orders", on_delete=models.PROTECT)
    seller = models.ForeignKey(Seller, related_name="orders", on_delete=models.PROTECT)
    status = models.CharField(
        max_length=32, choices=Status.choices, default=Status.AWAITING_FULFILLMENT
    )
    currency = models.CharField(max_length=3)
    subtotal_minor = models.PositiveBigIntegerField()
    discount_minor = models.PositiveBigIntegerField()
    shipping_minor = models.PositiveBigIntegerField()
    tax_minor = models.PositiveBigIntegerField()
    total_minor = models.PositiveBigIntegerField()
    totals_snapshot = models.JSONField(default=dict)
    shipping_snapshot = models.JSONField(default=dict)
    dispatch_due_at = models.DateTimeField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("order", "seller"), name="commerce_order_seller_unique")
        ]
        ordering = ("order_id", "seller_id")


class OrderLine(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller_order = models.ForeignKey(SellerOrder, related_name="lines", on_delete=models.PROTECT)
    checkout_line = models.OneToOneField(CheckoutLine, on_delete=models.PROTECT)
    offer = models.ForeignKey(Offer, on_delete=models.PROTECT)
    sku = models.ForeignKey(SKU, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    product_snapshot = models.JSONField(default=dict)
    offer_snapshot = models.JSONField(default=dict)
    price_components = models.JSONField(default=list)
    total_minor = models.PositiveBigIntegerField()
    is_sample = models.BooleanField(default=False)
    fulfillment_mode = models.CharField(max_length=16, default="regular")


class OrderTransition(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    order = models.ForeignKey(
        Order, null=True, blank=True, related_name="transitions", on_delete=models.PROTECT
    )
    seller_order = models.ForeignKey(
        SellerOrder,
        null=True,
        blank=True,
        related_name="transitions",
        on_delete=models.PROTECT,
    )
    from_state = models.CharField(max_length=40, blank=True)
    to_state = models.CharField(max_length=40)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    reason = models.CharField(max_length=300)
    channel = models.CharField(max_length=40)
    metadata = models.JSONField(default=dict)
    occurred_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("occurred_at",)
        constraints = [
            models.CheckConstraint(
                condition=(
                    Q(order__isnull=False, seller_order__isnull=True)
                    | Q(order__isnull=True, seller_order__isnull=False)
                ),
                name="commerce_transition_exact_target",
            )
        ]

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and OrderTransition.objects.filter(pk=self.pk).exists():
            raise ValueError("Order transitions are immutable")
        super().save(*args, **kwargs)


class PickupReservation(TimestampedModel):
    class Status(models.TextChoices):
        RESERVED = "reserved", "Reserved"
        READY = "ready", "Ready"
        COLLECTED = "collected", "Collected"
        EXPIRED = "expired", "Expired"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller_order = models.OneToOneField(
        SellerOrder, related_name="pickup_reservation", on_delete=models.PROTECT
    )
    pickup_point = models.ForeignKey(PickupPoint, on_delete=models.PROTECT)
    slot_start = models.DateTimeField()
    slot_end = models.DateTimeField()
    ready_code_hash = models.CharField(max_length=64)
    hold_until = models.DateTimeField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.RESERVED)


class Invoice(models.Model):
    class Status(models.TextChoices):
        ISSUED = "issued", "Issued"
        VOID = "void", "Void"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    number = models.CharField(max_length=36, unique=True)
    order = models.OneToOneField(Order, related_name="invoice", on_delete=models.PROTECT)
    currency = models.CharField(max_length=3)
    seller_breakdown = models.JSONField(default=list)
    totals_snapshot = models.JSONField(default=dict)
    content_hash = models.CharField(max_length=64)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ISSUED)
    issued_at = models.DateTimeField(auto_now_add=True)


class GiftReceipt(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    number = models.CharField(max_length=36, unique=True)
    order = models.OneToOneField(Order, related_name="gift_receipt", on_delete=models.PROTECT)
    hides_prices = models.BooleanField(default=True)
    content_hash = models.CharField(max_length=64)
    issued_at = models.DateTimeField(auto_now_add=True)


class PromotionRedemption(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    promotion = models.ForeignKey(Promotion, related_name="redemptions", on_delete=models.PROTECT)
    checkout = models.ForeignKey(CheckoutSession, on_delete=models.PROTECT)
    order = models.ForeignKey(Order, null=True, blank=True, on_delete=models.PROTECT)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.PROTECT)
    amount_minor = models.PositiveBigIntegerField()
    status = models.CharField(max_length=16, default="reserved")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("promotion", "checkout"), name="commerce_promotion_checkout_unique"
            )
        ]


class ReconciliationRun(models.Model):
    class Status(models.TextChoices):
        RUNNING = "running", "Running"
        MATCHED = "matched", "Matched"
        VARIANCE = "variance", "Variance"
        FAILED = "failed", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    provider = models.CharField(max_length=40)
    statement_date = models.DateField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.RUNNING)
    expected_count = models.PositiveIntegerField(default=0)
    matched_count = models.PositiveIntegerField(default=0)
    variance_count = models.PositiveIntegerField(default=0)
    expected_total_minor = models.PositiveBigIntegerField(default=0)
    matched_total_minor = models.PositiveBigIntegerField(default=0)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    initiated_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("provider", "statement_date"), name="commerce_reconciliation_daily"
            )
        ]
        ordering = ("-statement_date",)


class ReconciliationItem(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    run = models.ForeignKey(ReconciliationRun, related_name="items", on_delete=models.PROTECT)
    external_reference = models.CharField(max_length=160)
    payment_intent = models.ForeignKey(
        PaymentIntent, null=True, blank=True, on_delete=models.PROTECT
    )
    external_amount_minor = models.PositiveBigIntegerField()
    internal_amount_minor = models.PositiveBigIntegerField(default=0)
    variance_minor = models.BigIntegerField(default=0)
    status = models.CharField(max_length=24)
    resolution = models.CharField(max_length=500, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("run", "external_reference"), name="commerce_reconciliation_item_unique"
            )
        ]


class SavedForLaterItem(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="saved_cart_items", on_delete=models.CASCADE
    )
    offer = models.ForeignKey(Offer, related_name="saved_for_later", on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    selected_snapshot = models.JSONField(default=dict)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "offer"), name="commerce_saved_offer_user_unique"
            ),
            models.CheckConstraint(
                condition=Q(quantity__gte=1), name="commerce_saved_offer_quantity"
            ),
        ]
        ordering = ("-created_at",)


class ShippingTariffVersion(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    service = models.ForeignKey(
        ShippingService, related_name="tariff_versions", on_delete=models.PROTECT
    )
    zone = models.ForeignKey(
        ShippingZone, related_name="tariff_versions", on_delete=models.PROTECT
    )
    version = models.PositiveIntegerField()
    currency = models.CharField(max_length=3, default="IRR")
    volumetric_divisor = models.PositiveIntegerField(default=5000)
    insurance_bps = models.PositiveSmallIntegerField(default=0)
    cod_enabled = models.BooleanField(default=False)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField(null=True, blank=True)
    active = models.BooleanField(default=False)
    source_label = models.CharField(max_length=200)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("service", "zone", "version"),
                name="commerce_tariff_service_zone_version",
            ),
            models.CheckConstraint(
                condition=Q(insurance_bps__lte=10000), name="commerce_tariff_insurance_bps"
            ),
        ]


class ShippingWeightBand(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tariff = models.ForeignKey(
        ShippingTariffVersion, related_name="weight_bands", on_delete=models.CASCADE
    )
    minimum_grams = models.PositiveIntegerField(default=0)
    maximum_grams = models.PositiveIntegerField(null=True, blank=True)
    base_minor = models.PositiveBigIntegerField()
    excess_per_kg_minor = models.PositiveBigIntegerField(default=0)

    class Meta:
        ordering = ("minimum_grams",)
        constraints = [
            models.UniqueConstraint(
                fields=("tariff", "minimum_grams"), name="commerce_tariff_band_unique"
            ),
            models.CheckConstraint(
                condition=Q(maximum_grams__isnull=True)
                | Q(maximum_grams__gt=models.F("minimum_grams")),
                name="commerce_tariff_band_ordered",
            ),
        ]


class DeliverySlot(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    service = models.ForeignKey(
        ShippingService, related_name="delivery_slots", on_delete=models.PROTECT
    )
    zone = models.ForeignKey(ShippingZone, on_delete=models.PROTECT)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    capacity = models.PositiveIntegerField()
    reserved = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(ends_at__gt=models.F("starts_at")),
                name="commerce_delivery_slot_ordered",
            ),
            models.CheckConstraint(
                condition=Q(reserved__lte=models.F("capacity")),
                name="commerce_delivery_slot_capacity",
            ),
        ]


class PaymentProviderConfig(TimestampedModel):
    class Health(models.TextChoices):
        UNKNOWN = "unknown", "Unknown"
        HEALTHY = "healthy", "Healthy"
        DEGRADED = "degraded", "Degraded"
        DOWN = "down", "Down"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=60, unique=True)
    display_name = models.CharField(max_length=160)
    enabled = models.BooleanField(default=False)
    sandbox = models.BooleanField(default=True)
    credential_reference = models.CharField(max_length=240, blank=True)
    public_settings = models.JSONField(default=dict)
    supported_methods = models.JSONField(default=list)
    health = models.CharField(max_length=16, choices=Health.choices, default=Health.UNKNOWN)
    last_health_check_at = models.DateTimeField(null=True, blank=True)
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )


class CashOnDeliveryCollection(TimestampedModel):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        COLLECTED = "collected", "Collected"
        FAILED = "failed", "Failed"
        RETURNED = "returned", "Returned"
        RECONCILED = "reconciled", "Reconciled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    order = models.OneToOneField(
        Order, related_name="cod_collection", on_delete=models.PROTECT
    )
    amount_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3, default="IRR")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    carrier_reference = models.CharField(max_length=160, blank=True)
    collected_at = models.DateTimeField(null=True, blank=True)
    reconciled_at = models.DateTimeField(null=True, blank=True)
    evidence = models.JSONField(default=dict)


class InstallmentProvider(TimestampedModel):
    class Kind(models.TextChoices):
        INTERNAL = "internal", "Internal"
        EXTERNAL = "external", "External"
        SANDBOX = "sandbox", "Sandbox"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=60, unique=True)
    display_name = models.CharField(max_length=160)
    kind = models.CharField(max_length=16, choices=Kind.choices)
    enabled = models.BooleanField(default=False)
    credential_reference = models.CharField(max_length=240, blank=True)
    settings = models.JSONField(default=dict)
    health = models.CharField(max_length=16, default="unknown")
    legal_approval_reference = models.CharField(max_length=200, blank=True)


class InstallmentPlan(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    provider = models.ForeignKey(
        InstallmentProvider, related_name="plans", on_delete=models.PROTECT
    )
    code = models.SlugField(max_length=80)
    name = models.CharField(max_length=160)
    currency = models.CharField(max_length=3, default="IRR")
    minimum_minor = models.PositiveBigIntegerField(default=0)
    maximum_minor = models.PositiveBigIntegerField()
    down_payment_bps = models.PositiveSmallIntegerField(default=0)
    fee_bps = models.PositiveSmallIntegerField(default=0)
    installment_count = models.PositiveSmallIntegerField()
    interval_days = models.PositiveSmallIntegerField(default=30)
    late_fee_bps = models.PositiveSmallIntegerField(default=0)
    rules = models.JSONField(default=dict)
    enabled = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("provider", "code"), name="commerce_installment_plan_unique"
            ),
            models.CheckConstraint(
                condition=Q(maximum_minor__gte=models.F("minimum_minor")),
                name="commerce_installment_amount_range",
            ),
            models.CheckConstraint(
                condition=Q(down_payment_bps__lte=10000),
                name="commerce_installment_down_payment_bps",
            ),
            models.CheckConstraint(
                condition=Q(fee_bps__lte=10000), name="commerce_installment_fee_bps"
            ),
        ]


class CreditApplication(TimestampedModel):
    class Status(models.TextChoices):
        SUBMITTED = "submitted", "Submitted"
        UNDER_REVIEW = "under_review", "Under review"
        NEEDS_INFO = "needs_info", "Needs information"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"
        EXPIRED = "expired", "Expired"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="credit_applications", on_delete=models.PROTECT
    )
    provider = models.ForeignKey(InstallmentProvider, on_delete=models.PROTECT)
    requested_limit_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3, default="IRR")
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.SUBMITTED)
    consent_reference = models.CharField(max_length=160)
    evidence_references = models.JSONField(default=list)
    risk_score = models.PositiveSmallIntegerField(default=0)
    rule_results = models.JSONField(default=list)
    expires_at = models.DateTimeField(null=True, blank=True)


class CreditDecision(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    application = models.OneToOneField(
        CreditApplication, related_name="decision", on_delete=models.PROTECT
    )
    decision = models.CharField(max_length=20)
    approved_limit_minor = models.PositiveBigIntegerField(default=0)
    reason_codes = models.JSONField(default=list)
    rationale = models.CharField(max_length=500)
    decided_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    decided_at = models.DateTimeField(auto_now_add=True)
    mfa_verified = models.BooleanField(default=False)


class InstallmentAgreement(TimestampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        ACTIVE = "active", "Active"
        SETTLED = "settled", "Settled"
        DELINQUENT = "delinquent", "Delinquent"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    public_number = models.CharField(max_length=36, unique=True)
    application = models.ForeignKey(CreditApplication, on_delete=models.PROTECT)
    plan = models.ForeignKey(InstallmentPlan, on_delete=models.PROTECT)
    order = models.OneToOneField(
        Order, null=True, blank=True, related_name="installment_agreement", on_delete=models.PROTECT
    )
    principal_minor = models.PositiveBigIntegerField()
    fee_minor = models.PositiveBigIntegerField(default=0)
    down_payment_minor = models.PositiveBigIntegerField(default=0)
    outstanding_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3, default="IRR")
    terms_version = models.CharField(max_length=40)
    terms_hash = models.CharField(max_length=64)
    accepted_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.DRAFT)


class InstallmentSchedule(models.Model):
    class Status(models.TextChoices):
        SCHEDULED = "scheduled", "Scheduled"
        PARTIAL = "partial", "Partial"
        PAID = "paid", "Paid"
        OVERDUE = "overdue", "Overdue"
        WAIVED = "waived", "Waived"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    agreement = models.ForeignKey(
        InstallmentAgreement, related_name="schedule", on_delete=models.PROTECT
    )
    sequence = models.PositiveSmallIntegerField()
    due_at = models.DateTimeField()
    principal_minor = models.PositiveBigIntegerField()
    fee_minor = models.PositiveBigIntegerField(default=0)
    paid_minor = models.PositiveBigIntegerField(default=0)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.SCHEDULED)
    paid_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("agreement", "sequence"), name="commerce_installment_schedule_unique"
            )
        ]


class InstallmentAllocation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    schedule = models.ForeignKey(
        InstallmentSchedule, related_name="allocations", on_delete=models.PROTECT
    )
    payment_intent = models.ForeignKey(PaymentIntent, on_delete=models.PROTECT)
    amount_minor = models.PositiveBigIntegerField()
    idempotency_key = models.CharField(max_length=160, unique=True)
    allocated_at = models.DateTimeField(auto_now_add=True)
