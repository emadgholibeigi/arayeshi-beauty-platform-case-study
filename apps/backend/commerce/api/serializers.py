from __future__ import annotations

from rest_framework import serializers


class CartCreateSerializer(serializers.Serializer):  # type: ignore[misc]
    currency = serializers.RegexField(r"^[A-Z]{3}$", default="IRR")


class CartLineInputSerializer(serializers.Serializer):  # type: ignore[misc]
    offer_id = serializers.UUIDField()
    quantity = serializers.IntegerField(min_value=1, max_value=100)
    fulfillment_mode = serializers.ChoiceField(choices=("regular", "preorder"), default="regular")


class CartLineUpdateSerializer(serializers.Serializer):  # type: ignore[misc]
    quantity = serializers.IntegerField(min_value=1, max_value=100)


class CartMergeSerializer(serializers.Serializer):  # type: ignore[misc]
    guest_token = serializers.CharField(min_length=20, max_length=200, write_only=True)
    currency = serializers.RegexField(r"^[A-Z]{3}$", default="IRR")


class BundleInputSerializer(serializers.Serializer):  # type: ignore[misc]
    bundle_id = serializers.UUIDField()
    offers = serializers.DictField(
        child=serializers.UUIDField(),
        help_text="Map each bundle SKU UUID to the exact selected offer UUID.",
    )


class CommerceAddressSerializer(serializers.Serializer):  # type: ignore[misc]
    country_code = serializers.RegexField(r"^[A-Za-z]{2}$")
    region_code = serializers.CharField(max_length=80, required=False, allow_blank=True)
    city = serializers.CharField(max_length=100)
    postal_code = serializers.CharField(max_length=20)
    district = serializers.CharField(max_length=120, required=False, allow_blank=True, default="")
    line1 = serializers.CharField(max_length=240)
    line2 = serializers.CharField(max_length=240, required=False, allow_blank=True, default="")
    plate = serializers.CharField(max_length=30, required=False, allow_blank=True, default="")
    unit = serializers.CharField(max_length=30, required=False, allow_blank=True, default="")
    recipient_name = serializers.CharField(max_length=160)
    phone = serializers.CharField(max_length=32)

    def validate(self, attrs):  # type: ignore[no-untyped-def]
        translation = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
        attrs["country_code"] = attrs["country_code"].upper()
        postal_code = attrs["postal_code"].translate(translation).replace("-", "")
        if attrs["country_code"] == "IR" and (
            len(postal_code) != 10 or not postal_code.isdigit()
        ):
            raise serializers.ValidationError(
                {"postal_code": "کدپستی ایران باید دقیقاً ده رقم باشد."}
            )
        attrs["postal_code"] = postal_code
        return attrs


class ShippingOptionsInputSerializer(serializers.Serializer):  # type: ignore[misc]
    address = CommerceAddressSerializer()


class GiftInputSerializer(serializers.Serializer):  # type: ignore[misc]
    wrap_option_id = serializers.UUIDField(required=False, allow_null=True)
    recipient = serializers.CharField(max_length=160, required=False, allow_blank=True)
    message = serializers.CharField(max_length=500, required=False, allow_blank=True)
    hide_price = serializers.BooleanField(default=True)


class CheckoutInputSerializer(serializers.Serializer):  # type: ignore[misc]
    address = CommerceAddressSerializer()
    shipping_selections = serializers.DictField(child=serializers.DictField(), default=dict)
    coupon_code = serializers.CharField(max_length=100, required=False, allow_blank=True)
    age_confirmed = serializers.BooleanField(default=False)
    accept_changes = serializers.BooleanField(default=False)
    gift = GiftInputSerializer(required=False)


class AcceptedDocumentSerializer(serializers.Serializer):  # type: ignore[misc]
    purpose = serializers.ChoiceField(choices=("terms_of_sale", "privacy", "return_policy"))
    version = serializers.CharField(max_length=40)
    content_hash = serializers.RegexField(r"^[a-f0-9]{64}$")


class CheckoutConfirmSerializer(serializers.Serializer):  # type: ignore[misc]
    accepted_documents = AcceptedDocumentSerializer(many=True, min_length=3, max_length=3)


class PaymentIntentInputSerializer(serializers.Serializer):  # type: ignore[misc]
    provider = serializers.ChoiceField(
        choices=("sandbox", "zarinpal", "cash_on_delivery", "installment"),
        default="sandbox",
    )


class SandboxPaymentSerializer(serializers.Serializer):  # type: ignore[misc]
    attempt_token = serializers.CharField(min_length=32, max_length=128, write_only=True)
    outcome = serializers.ChoiceField(choices=("captured", "failed", "pending", "unknown"))


class WebhookSerializer(serializers.Serializer):  # type: ignore[misc]
    event_id = serializers.CharField(max_length=160)
    provider_reference = serializers.CharField(max_length=120)
    status = serializers.ChoiceField(
        choices=("captured", "failed", "cancelled", "authorized", "pending", "unknown")
    )
    amount_minor = serializers.IntegerField(min_value=0)
    currency = serializers.RegexField(r"^[A-Z]{3}$")
    occurred_at = serializers.DateTimeField(required=False)
    failure_code = serializers.CharField(max_length=80, required=False, allow_blank=True)


class WaitlistInputSerializer(serializers.Serializer):  # type: ignore[misc]
    sku_id = serializers.UUIDField()
    market = serializers.RegexField(r"^[A-Z]{2}$")
    consent_id = serializers.UUIDField()


class ReconciliationInputSerializer(serializers.Serializer):  # type: ignore[misc]
    statement_date = serializers.DateField()
    rows = serializers.ListField(child=serializers.DictField(), required=False)


class SavedForLaterInputSerializer(serializers.Serializer):  # type: ignore[misc]
    offer_id = serializers.UUIDField()
    quantity = serializers.IntegerField(min_value=1, max_value=100, default=1)


class PromotionValidationInputSerializer(serializers.Serializer):  # type: ignore[misc]
    code = serializers.CharField(min_length=1, max_length=100)
    subtotal_minor = serializers.IntegerField(min_value=0)


class InstallmentQuoteInputSerializer(serializers.Serializer):  # type: ignore[misc]
    amount_minor = serializers.IntegerField(min_value=1)
    currency = serializers.RegexField(r"^[A-Z]{3}$", default="IRR")


class CreditApplicationInputSerializer(serializers.Serializer):  # type: ignore[misc]
    provider_id = serializers.UUIDField()
    requested_limit_minor = serializers.IntegerField(min_value=1)
    consent_reference = serializers.CharField(min_length=3, max_length=160)


class PaymentProviderConfigInputSerializer(serializers.Serializer):  # type: ignore[misc]
    code = serializers.ChoiceField(choices=("sandbox", "zarinpal", "cash_on_delivery"))
    display_name = serializers.CharField(max_length=160)
    enabled = serializers.BooleanField(default=False)
    sandbox = serializers.BooleanField(default=True)
    credential_reference = serializers.CharField(max_length=240, required=False, allow_blank=True)
    public_settings = serializers.DictField(default=dict)
    supported_methods = serializers.ListField(
        child=serializers.CharField(max_length=40), default=list
    )


class InstallmentDecisionInputSerializer(serializers.Serializer):  # type: ignore[misc]
    decision = serializers.ChoiceField(choices=("approved", "rejected"))
    approved_limit_minor = serializers.IntegerField(min_value=0, default=0)
    reason_codes = serializers.ListField(
        child=serializers.CharField(max_length=80), min_length=1
    )
    rationale = serializers.CharField(min_length=10, max_length=500)
    mfa_verified = serializers.BooleanField()


class BundleSummarySerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    name = serializers.CharField()


class CartLineOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    offer_id = serializers.UUIDField()
    quantity = serializers.IntegerField()
    fulfillment_mode = serializers.CharField()
    bundle = BundleSummarySerializer(allow_null=True)
    snapshot = serializers.DictField()
    current = serializers.DictField()
    changes = serializers.ListField(child=serializers.CharField())
    estimated_total_minor = serializers.IntegerField()


class CartOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    currency = serializers.CharField()
    status = serializers.CharField()
    version = serializers.IntegerField()
    expires_at = serializers.DateTimeField()
    lines = CartLineOutputSerializer(many=True)
    estimated_total_minor = serializers.IntegerField()
    notice = serializers.CharField()
    guest_token = serializers.CharField(required=False)


class ShippingZoneOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    code = serializers.CharField()
    name = serializers.CharField()


class ShippingRateOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    rate_id = serializers.UUIDField()
    service_id = serializers.UUIDField()
    service_code = serializers.CharField()
    name = serializers.CharField()
    kind = serializers.CharField()
    provider = serializers.CharField()
    amount_minor = serializers.IntegerField()
    minimum_hours = serializers.IntegerField()
    maximum_hours = serializers.IntegerField()
    cutoff_hour_local = serializers.IntegerField()


class PickupPointOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    code = serializers.CharField()
    name = serializers.CharField()
    city = serializers.CharField()
    hours = serializers.DictField()
    hold_hours = serializers.IntegerField()


class SellerShippingOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    seller_id = serializers.UUIDField()
    seller_name = serializers.CharField()
    quantity = serializers.IntegerField()
    rates = ShippingRateOutputSerializer(many=True)
    pickup_points = PickupPointOutputSerializer(many=True)


class ShippingOptionsOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    zone = ShippingZoneOutputSerializer()
    sellers = SellerShippingOutputSerializer(many=True)


class CheckoutTotalsSerializer(serializers.Serializer):  # type: ignore[misc]
    subtotal_minor = serializers.IntegerField()
    item_discount_minor = serializers.IntegerField()
    order_discount_minor = serializers.IntegerField()
    shipping_minor = serializers.IntegerField()
    shipping_discount_minor = serializers.IntegerField()
    tax_minor = serializers.IntegerField()
    gift_wrap_minor = serializers.IntegerField()
    total_minor = serializers.IntegerField()


class CheckoutLineOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    offer_id = serializers.UUIDField()
    seller_id = serializers.UUIDField()
    quantity = serializers.IntegerField()
    is_sample = serializers.BooleanField()
    fulfillment_mode = serializers.CharField()
    product = serializers.DictField()
    price_components = serializers.ListField(child=serializers.DictField())
    total_minor = serializers.IntegerField()


class CheckoutConsentOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    purpose = serializers.CharField()
    document_version = serializers.CharField()
    content_hash = serializers.CharField()
    granted_at = serializers.DateTimeField()


class DestinationOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    country_code = serializers.CharField()
    region_code = serializers.CharField()
    city = serializers.CharField()


class CheckoutOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    cart_id = serializers.UUIDField()
    status = serializers.CharField()
    currency = serializers.CharField()
    quote_version = serializers.IntegerField()
    calculation_version = serializers.CharField()
    expires_at = serializers.DateTimeField()
    changes = serializers.ListField(child=serializers.DictField())
    changes_accepted = serializers.BooleanField()
    shipping_selections = serializers.DictField()
    totals = CheckoutTotalsSerializer()
    lines = CheckoutLineOutputSerializer(many=True)
    consents = CheckoutConsentOutputSerializer(many=True)
    destination = DestinationOutputSerializer(required=False)


class CheckoutDocumentOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    purpose = serializers.CharField()
    version = serializers.CharField()
    content_hash = serializers.CharField()
    url = serializers.CharField()


class CheckoutDocumentsOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    documents = CheckoutDocumentOutputSerializer(many=True)


class PaymentAttemptOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    provider_reference = serializers.CharField()
    status = serializers.CharField()
    redirect_url = serializers.CharField(allow_null=True)


class PaymentOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    public_reference = serializers.CharField()
    checkout_id = serializers.UUIDField()
    status = serializers.CharField()
    provider = serializers.CharField()
    amount_minor = serializers.IntegerField()
    currency = serializers.CharField()
    expires_at = serializers.DateTimeField()
    attempt = PaymentAttemptOutputSerializer(allow_null=True)
    order_public_number = serializers.CharField(allow_null=True)


class WebhookOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    event_id = serializers.CharField()
    status = serializers.CharField()
    duplicate = serializers.BooleanField()
    payment = PaymentOutputSerializer(allow_null=True)


class TimelineOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    from_state = serializers.CharField()
    to = serializers.CharField()
    reason = serializers.CharField()
    channel = serializers.CharField()
    occurred_at = serializers.DateTimeField()


class OrderLineOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    quantity = serializers.IntegerField()
    product = serializers.DictField()
    price_components = serializers.ListField(child=serializers.DictField())
    total_minor = serializers.IntegerField()
    is_sample = serializers.BooleanField()
    fulfillment_mode = serializers.CharField()


class SellerSummarySerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    name = serializers.CharField()


class SellerOrderOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    public_number = serializers.CharField()
    seller = SellerSummarySerializer()
    status = serializers.CharField()
    totals = serializers.DictField()
    shipping = serializers.DictField()
    dispatch_due_at = serializers.DateTimeField()
    lines = OrderLineOutputSerializer(many=True)
    timeline = TimelineOutputSerializer(many=True)


class InvoiceOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    number = serializers.CharField()
    status = serializers.CharField()
    content_hash = serializers.CharField()


class GiftReceiptOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    number = serializers.CharField()
    hides_prices = serializers.BooleanField()
    content_hash = serializers.CharField()


class OrderOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    public_number = serializers.CharField()
    status = serializers.CharField()
    currency = serializers.CharField()
    placed_at = serializers.DateTimeField()
    totals = serializers.DictField()
    invoice = InvoiceOutputSerializer()
    gift_receipt = GiftReceiptOutputSerializer(allow_null=True)
    seller_orders = SellerOrderOutputSerializer(many=True)
    timeline = TimelineOutputSerializer(many=True)
    phase_boundary = serializers.CharField()


class OrderListOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    results = OrderOutputSerializer(many=True)


class WaitlistOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    status = serializers.CharField()


class WaitlistItemOutputSerializer(WaitlistOutputSerializer):
    sku_id = serializers.UUIDField()
    sku_name = serializers.CharField()
    market = serializers.CharField()


class WaitlistListOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    results = WaitlistItemOutputSerializer(many=True)


class ReconciliationOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    status = serializers.CharField()
    expected_count = serializers.IntegerField()
    matched_count = serializers.IntegerField()
    variance_count = serializers.IntegerField()


class CommerceOptionsOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    bundles = serializers.ListField(child=serializers.DictField())
    gift_wrap = serializers.ListField(child=serializers.DictField())
    preorders = serializers.ListField(child=serializers.DictField())


class CommerceDashboardOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    active_carts = serializers.IntegerField()
    live_checkouts = serializers.IntegerField()
    expired_reservations = serializers.IntegerField()
    payments = serializers.DictField(child=serializers.IntegerField())
    orders = serializers.IntegerField()
    seller_orders = serializers.IntegerField()
    webhook_failures = serializers.IntegerField()
    reconciliation_variances = serializers.IntegerField()


class CommerceGenericOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    """Schema marker for governed free-form commerce projections."""
