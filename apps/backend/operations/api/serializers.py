from rest_framework import serializers


class PackageLineInputSerializer(serializers.Serializer):  # type: ignore[misc]
    order_line_id = serializers.UUIDField()
    quantity = serializers.IntegerField(min_value=1, max_value=1000)
    lot_code = serializers.CharField(max_length=120, required=False, allow_blank=True)
    serials = serializers.ListField(child=serializers.CharField(max_length=160), required=False)
    expiry_date = serializers.DateField(required=False, allow_null=True)


class PackageInputSerializer(serializers.Serializer):  # type: ignore[misc]
    lines = PackageLineInputSerializer(many=True, min_length=1)
    weight_grams = serializers.IntegerField(min_value=1, max_value=500000)


class ShipmentInputSerializer(serializers.Serializer):  # type: ignore[misc]
    carrier_code = serializers.SlugField(max_length=60)
    tracking_code = serializers.CharField(max_length=120)


class CarrierEventInputSerializer(serializers.Serializer):  # type: ignore[misc]
    event_id = serializers.CharField(max_length=160)
    tracking_code = serializers.CharField(max_length=120)
    status = serializers.ChoiceField(
        choices=(
            "label_created",
            "pickup_scheduled",
            "in_transit",
            "out_for_delivery",
            "delivered",
            "delivery_failed",
            "return_to_origin",
            "lost",
            "damaged",
        )
    )
    occurred_at = serializers.DateTimeField()
    proof = serializers.DictField(required=False)


class ReturnItemInputSerializer(serializers.Serializer):  # type: ignore[misc]
    order_line_id = serializers.UUIDField()
    quantity = serializers.IntegerField(min_value=1, max_value=1000)


class ReturnInputSerializer(serializers.Serializer):  # type: ignore[misc]
    order_public_number = serializers.CharField(max_length=36)
    reason_code = serializers.CharField(max_length=80)
    description = serializers.CharField(max_length=2000)
    requested_resolution = serializers.ChoiceField(
        choices=("source_refund", "wallet_credit", "replacement"), default="source_refund"
    )
    items = ReturnItemInputSerializer(many=True, min_length=1)


class InspectionItemSerializer(serializers.Serializer):  # type: ignore[misc]
    return_item_id = serializers.UUIDField()
    outcome = serializers.ChoiceField(
        choices=("restock", "damaged", "counterfeit_suspected", "customer_damage", "dispose")
    )
    evidence = serializers.ListField(child=serializers.DictField(), required=False)


class InspectionInputSerializer(serializers.Serializer):  # type: ignore[misc]
    outcomes = InspectionItemSerializer(many=True, min_length=1)
    note = serializers.CharField(max_length=500)


class ApprovalInputSerializer(serializers.Serializer):  # type: ignore[misc]
    reason = serializers.CharField(max_length=500)


class ReturnDisputeInputSerializer(serializers.Serializer):  # type: ignore[misc]
    reason_code = serializers.CharField(max_length=80)
    statement = serializers.CharField(min_length=3, max_length=5000)
    evidence = serializers.ListField(child=serializers.DictField(), required=False)


class ReturnDisputeResolutionSerializer(serializers.Serializer):  # type: ignore[misc]
    resolution_code = serializers.CharField(max_length=80)
    resolution_note = serializers.CharField(min_length=3, max_length=500)
    impact_snapshot = serializers.DictField()


class SourcingInputSerializer(serializers.Serializer):  # type: ignore[misc]
    request_type = serializers.ChoiceField(choices=("brand", "product", "variant", "restock"))
    name = serializers.CharField(max_length=240)
    latin_name = serializers.CharField(max_length=240, required=False, allow_blank=True)
    brand_name = serializers.CharField(max_length=180, required=False, allow_blank=True)
    official_url = serializers.URLField(required=False, allow_blank=True)
    barcode = serializers.CharField(max_length=32, required=False, allow_blank=True)
    market = serializers.RegexField(r"^[A-Z]{2}$")
    visibility = serializers.ChoiceField(choices=("private", "public"), default="private")
    details = serializers.DictField(required=False)


class SourcingTransitionInputSerializer(serializers.Serializer):  # type: ignore[misc]
    to_state = serializers.CharField(max_length=32)
    public_note = serializers.CharField(max_length=500, required=False, allow_blank=True)
    internal_note = serializers.CharField(max_length=2000, required=False, allow_blank=True)
    reason_code = serializers.CharField(max_length=80)
    linked_sku_id = serializers.UUIDField(required=False, allow_null=True)


class TicketInputSerializer(serializers.Serializer):  # type: ignore[misc]
    category = serializers.ChoiceField(
        choices=(
            "order",
            "payment",
            "shipping",
            "return",
            "product",
            "authenticity",
            "account",
            "seller",
            "finance",
            "sourcing",
            "technical",
            "privacy",
        )
    )
    severity = serializers.ChoiceField(choices=("low", "normal", "high", "urgent"))
    subject = serializers.CharField(max_length=240)
    message = serializers.CharField(max_length=5000)
    channel = serializers.ChoiceField(
        choices=("in_app", "chat", "email", "phone", "telegram"), default="in_app"
    )
    order_public_number = serializers.CharField(max_length=36, required=False, allow_blank=True)


class TicketMessageInputSerializer(serializers.Serializer):  # type: ignore[misc]
    body = serializers.CharField(max_length=5000)
    kind = serializers.ChoiceField(choices=("public", "internal"), default="public")
    channel = serializers.ChoiceField(
        choices=("in_app", "chat", "email", "phone", "telegram"), default="in_app"
    )
    external_message_id = serializers.CharField(max_length=160, required=False, allow_blank=True)


class TicketTransitionInputSerializer(serializers.Serializer):  # type: ignore[misc]
    to_state = serializers.ChoiceField(
        choices=(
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
    reason_code = serializers.CharField(max_length=80)
    public_note = serializers.CharField(max_length=500, required=False, allow_blank=True)
    internal_note = serializers.CharField(max_length=2000, required=False, allow_blank=True)


class AssistantInputSerializer(serializers.Serializer):  # type: ignore[misc]
    question = serializers.CharField(max_length=4000)
    conversation_id = serializers.UUIDField(required=False, allow_null=True)
    locale = serializers.ChoiceField(choices=("fa", "en"), default="fa")
    memory_consent = serializers.BooleanField(default=False)


class ToolDraftInputSerializer(serializers.Serializer):  # type: ignore[misc]
    conversation_id = serializers.UUIDField()
    tool_name = serializers.ChoiceField(
        choices=("draft_cart", "draft_sourcing", "draft_ticket", "order_status")
    )
    arguments = serializers.DictField()


class ConsultationInputSerializer(serializers.Serializer):  # type: ignore[misc]
    specialty = serializers.ChoiceField(
        choices=("cosmetic_product", "skin_care", "hair_care", "authenticity")
    )
    channel = serializers.ChoiceField(choices=("chat", "voice", "video"))
    starts_at = serializers.DateTimeField()
    consent_reference = serializers.CharField(max_length=120)


class ConsultationChangeInputSerializer(serializers.Serializer):  # type: ignore[misc]
    action = serializers.ChoiceField(choices=("reschedule", "cancel"))
    starts_at = serializers.DateTimeField(required=False)
    reason = serializers.CharField(max_length=300, required=False, allow_blank=True)

    def validate(self, attrs):  # type: ignore[no-untyped-def]
        if attrs["action"] == "reschedule" and "starts_at" not in attrs:
            raise serializers.ValidationError({"starts_at": "This field is required"})
        if attrs["action"] == "cancel" and not attrs.get("reason"):
            raise serializers.ValidationError({"reason": "This field is required"})
        return attrs


class FeatureFlagRollbackInputSerializer(serializers.Serializer):  # type: ignore[misc]
    revision_id = serializers.UUIDField()
    reason = serializers.CharField(max_length=300)


class AnalyticsInputSerializer(serializers.Serializer):  # type: ignore[misc]
    event_name = serializers.CharField(max_length=120)
    occurred_at = serializers.DateTimeField()
    surface = serializers.ChoiceField(choices=("storefront", "android", "ios", "windows"))
    properties = serializers.DictField(required=False)
    consent_scope = serializers.CharField(max_length=40)
    object_type = serializers.CharField(max_length=60, required=False, allow_blank=True)
    object_id = serializers.CharField(max_length=120, required=False, allow_blank=True)


class FeatureFlagInputSerializer(serializers.Serializer):  # type: ignore[misc]
    enabled = serializers.BooleanField()
    rules = serializers.DictField(default=dict)
    kill_switch = serializers.BooleanField(default=False)
    reason = serializers.CharField(max_length=300)


class SettlementInputSerializer(serializers.Serializer):  # type: ignore[misc]
    statement_id = serializers.UUIDField()


class MarketingPreferenceInputSerializer(serializers.Serializer):  # type: ignore[misc]
    topic = serializers.CharField(max_length=80)
    channel = serializers.ChoiceField(choices=("email", "sms", "push", "in_app"))
    enabled = serializers.BooleanField()
    frequency_cap_per_week = serializers.IntegerField(min_value=0, max_value=14, default=3)
    quiet_hours = serializers.DictField(required=False)


class GovernedExportInputSerializer(serializers.Serializer):  # type: ignore[misc]
    domain = serializers.CharField(max_length=80)
    reason = serializers.CharField(min_length=10, max_length=500)
    columns = serializers.ListField(
        child=serializers.CharField(max_length=100), min_length=1, max_length=100
    )
    filters = serializers.DictField(required=False)
    row_limit = serializers.IntegerField(min_value=1, max_value=100000)


class ImpersonationInputSerializer(serializers.Serializer):  # type: ignore[misc]
    subject_id = serializers.UUIDField()
    ticket_reference = serializers.CharField(max_length=160)
    reason = serializers.CharField(min_length=10, max_length=500)
    mfa_verified = serializers.BooleanField()


class RiskAppealInputSerializer(serializers.Serializer):  # type: ignore[misc]
    statement = serializers.CharField(min_length=10, max_length=5000)
    evidence = serializers.ListField(child=serializers.DictField(), required=False)


class GenericOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    """Free-form response object used until a dedicated response schema is available."""


class BehaviorEventInputSerializer(serializers.Serializer):  # type: ignore[misc]
    event = serializers.ChoiceField(
        choices=(
            "view",
            "search",
            "click",
            "wishlist",
            "cart_add",
            "purchase",
            "rating",
            "return",
            "hide",
            "not_interested",
        )
    )
    surface = serializers.ChoiceField(choices=("storefront", "android", "ios", "windows"))
    consent_scope = serializers.ChoiceField(choices=("personalization",))
    idempotency_key = serializers.CharField(max_length=160)
    occurred_at = serializers.DateTimeField()
    session_token = serializers.CharField(max_length=240, required=False, allow_blank=True)
    sku_id = serializers.UUIDField(required=False, allow_null=True)
    query = serializers.CharField(max_length=300, required=False, allow_blank=True)
    context = serializers.DictField(required=False)


class RecommendationQuerySerializer(serializers.Serializer):  # type: ignore[misc]
    session_token = serializers.CharField(max_length=240, required=False, allow_blank=True)
    limit = serializers.IntegerField(min_value=1, max_value=50, default=20)
    personalized = serializers.BooleanField(default=False)


class SubscriptionInputSerializer(serializers.Serializer):  # type: ignore[misc]
    plan_id = serializers.UUIDField()


class AIProviderInputSerializer(serializers.Serializer):  # type: ignore[misc]
    code = serializers.SlugField(max_length=60)
    kind = serializers.ChoiceField(choices=("openai", "deepseek", "self_hosted", "sandbox"))
    display_name = serializers.CharField(max_length=160)
    base_url = serializers.URLField(max_length=500, required=False, allow_blank=True)
    credential_reference = serializers.CharField(
        max_length=240, required=False, allow_blank=True
    )
    enabled = serializers.BooleanField(default=False)
    priority = serializers.IntegerField(min_value=1, max_value=1000, default=100)
    data_classification_limit = serializers.ChoiceField(
        choices=("public", "internal", "sensitive"), default="public"
    )
    settings = serializers.DictField(required=False)


class AIResearchInputSerializer(serializers.Serializer):  # type: ignore[misc]
    question = serializers.CharField(min_length=3, max_length=1000)
    allowed_domains = serializers.ListField(
        child=serializers.CharField(max_length=240), min_length=1, max_length=20
    )
    product_id = serializers.UUIDField(required=False, allow_null=True)


class NarrationRequestInputSerializer(serializers.Serializer):  # type: ignore[misc]
    product_id = serializers.UUIDField()
    product_revision_id = serializers.UUIDField()
    locale = serializers.CharField(max_length=10, default="fa-IR")
    voice = serializers.CharField(max_length=80, default="warm_fa")
    tone = serializers.CharField(max_length=80, default="warm_professional")
    target_duration_seconds = serializers.IntegerField(min_value=15, max_value=600, default=90)


class NarrationScriptInputSerializer(serializers.Serializer):  # type: ignore[misc]
    script = serializers.CharField(min_length=20, max_length=12000)
    transcript = serializers.CharField(min_length=20, max_length=12000)
    pronunciation_guide = serializers.DictField(required=False)
    citations = serializers.ListField(child=serializers.DictField(), min_length=1)
    generated_by_model = serializers.CharField(max_length=160)
    approve = serializers.BooleanField(default=False)


class ProductAudioPublishInputSerializer(serializers.Serializer):  # type: ignore[misc]
    script_id = serializers.UUIDField()
    provider = serializers.CharField(max_length=60)
    model_id = serializers.CharField(max_length=160)
    storage_reference = serializers.CharField(max_length=500)
    content_hash = serializers.RegexField(r"^[0-9a-f]{64}$")
    mime_type = serializers.CharField(max_length=80, default="audio/mpeg")
    duration_ms = serializers.IntegerField(min_value=1000, max_value=3600000)
    quality_report = serializers.DictField()
    publish = serializers.BooleanField(default=False)


class RealtimeSessionInputSerializer(serializers.Serializer):  # type: ignore[misc]
    conversation_id = serializers.UUIDField(required=False, allow_null=True)
    locale = serializers.CharField(max_length=10, default="fa-IR")
    voice = serializers.CharField(max_length=80, default="warm_fa")
