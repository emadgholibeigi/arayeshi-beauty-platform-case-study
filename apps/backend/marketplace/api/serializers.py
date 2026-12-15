from __future__ import annotations

from typing import Any

from rest_framework import serializers

from marketplace.models import (
    AuthenticityEvidence,
    CatalogOfferGap,
    InventoryJournal,
    Offer,
    OfferPrice,
    Seller,
    SellerApplication,
    SellerCapability,
    SellerDocument,
    SellerFeed,
    SellerFeedRun,
    SellerMember,
    StockItem,
    Warehouse,
)


class SellerDocumentSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    upload_status = serializers.CharField(source="upload.status", read_only=True)

    class Meta:
        model = SellerDocument
        exclude = ("reference_hash",)
        read_only_fields = (
            "id",
            "application",
            "seller",
            "status",
            "verified_by",
            "verified_at",
            "rejection_reason",
            "created_at",
            "updated_at",
        )


class SellerApplicationSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    documents = SellerDocumentSerializer(many=True, read_only=True)

    class Meta:
        model = SellerApplication
        exclude = (
            "registration_number_hash",
            "tax_id_hash",
            "sensitive_payload_encrypted",
        )
        read_only_fields = (
            "id",
            "applicant",
            "status",
            "risk_flags",
            "checklist",
            "contract_version",
            "contract_hash",
            "contract_accepted_at",
            "submitted_at",
            "reviewed_by",
            "reviewed_at",
            "decision_reason",
            "corrective_action",
            "revalidation_due_at",
            "lock_version",
            "created_at",
            "updated_at",
        )


class ApplicationCreateSerializer(serializers.Serializer):  # type: ignore[misc]
    legal_type = serializers.ChoiceField(choices=SellerApplication.LegalType.choices)
    display_name = serializers.CharField(max_length=180)
    registration_country = serializers.CharField(min_length=2, max_length=2)
    registration_number = serializers.CharField(max_length=120)
    tax_id = serializers.CharField(max_length=120, required=False, allow_blank=True)
    legal_name = serializers.CharField(max_length=220)
    beneficial_owners = serializers.ListField(child=serializers.DictField(), default=list)
    requested_scopes = serializers.ListField(child=serializers.DictField(), default=list)


class ApplicationDocumentInputSerializer(serializers.Serializer):  # type: ignore[misc]
    upload_id = serializers.UUIDField()
    document_type = serializers.ChoiceField(choices=SellerDocument.DocumentType.choices)
    issuer = serializers.CharField(max_length=180, required=False, allow_blank=True)
    reference = serializers.CharField(max_length=180, required=False, allow_blank=True)
    issued_at = serializers.DateField(required=False, allow_null=True)
    expires_at = serializers.DateField(required=False, allow_null=True)


class ApplicationSubmitSerializer(serializers.Serializer):  # type: ignore[misc]
    contract_accepted = serializers.BooleanField()

    def validate_contract_accepted(self, value: bool) -> bool:
        if not value:
            raise serializers.ValidationError("Contract acceptance is required")
        return value


class ReviewSerializer(serializers.Serializer):  # type: ignore[misc]
    approve = serializers.BooleanField()
    note = serializers.CharField(max_length=500, required=False, allow_blank=True)


class ApplicationDecisionSerializer(serializers.Serializer):  # type: ignore[misc]
    decision = serializers.ChoiceField(choices=("approve", "needs_info", "reject"))
    reason = serializers.CharField(max_length=500)
    corrective_action = serializers.CharField(max_length=500, required=False, allow_blank=True)


class SellerSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = Seller
        fields = (
            "id",
            "display_name",
            "slug",
            "legal_type",
            "registration_country",
            "status",
            "risk_tier",
            "commission_bps",
            "authenticity_score",
            "service_score",
            "approved_at",
            "valid_until",
            "suspension_reason",
        )
        read_only_fields = fields


class WarehouseSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    address = serializers.JSONField(write_only=True)
    masked_address = serializers.CharField(read_only=True)

    class Meta:
        model = Warehouse
        exclude = ("address_encrypted",)
        read_only_fields = ("id", "seller", "created_at", "updated_at")

    def create(self, validated_data: dict[str, Any]) -> Warehouse:
        address = validated_data.pop("address")
        warehouse = Warehouse(**validated_data)
        warehouse.set_address(address)
        warehouse.save()
        return warehouse


class OfferSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    seller_name = serializers.CharField(source="seller.display_name", read_only=True)
    sku_code = serializers.CharField(source="sku.code", read_only=True)
    sku_name = serializers.CharField(source="sku.name", read_only=True)
    warehouse_name = serializers.CharField(source="warehouse.name", read_only=True)

    class Meta:
        model = Offer
        fields = "__all__"
        read_only_fields = (
            "id",
            "seller",
            "sales_channel",
            "status",
            "freshness_expires_at",
            "suspension_reason",
            "created_by",
            "reviewed_by",
            "reviewed_at",
            "lock_version",
            "created_at",
            "updated_at",
        )


class OfferInputSerializer(serializers.Serializer):  # type: ignore[misc]
    sku_id = serializers.UUIDField()
    warehouse_id = serializers.UUIDField()
    lead_time_hours = serializers.IntegerField(min_value=0, max_value=720, default=24)
    min_order_quantity = serializers.IntegerField(min_value=1, max_value=1000, default=1)
    max_order_quantity = serializers.IntegerField(min_value=1, max_value=10000, default=10)
    authenticity_policy = serializers.CharField(max_length=500)
    return_policy = serializers.CharField(max_length=500)
    source_label = serializers.CharField(max_length=200)
    source_timestamp = serializers.DateTimeField()

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        if attrs["max_order_quantity"] < attrs["min_order_quantity"]:
            raise serializers.ValidationError("Maximum quantity must be at least minimum")
        return attrs


class OfferPriceSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = OfferPrice
        fields = "__all__"
        read_only_fields = (
            "id",
            "offer",
            "status",
            "outlier_status",
            "review_note",
            "created_by",
            "reviewed_by",
            "reviewed_at",
            "created_at",
            "updated_at",
        )


class OfferPriceInputSerializer(serializers.Serializer):  # type: ignore[misc]
    list_minor = serializers.IntegerField(min_value=1)
    sale_minor = serializers.IntegerField(min_value=1)
    tax_minor = serializers.IntegerField(min_value=0, default=0)
    currency = serializers.ChoiceField(choices=("IRR", "USD", "EUR", "AED"))
    starts_at = serializers.DateTimeField()
    ends_at = serializers.DateTimeField(required=False, allow_null=True)
    source_label = serializers.CharField(max_length=200)
    observed_at = serializers.DateTimeField()


class StockItemSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    available = serializers.IntegerField(read_only=True)
    sku_code = serializers.CharField(source="sku.code", read_only=True)
    warehouse_code = serializers.CharField(source="warehouse.code", read_only=True)

    class Meta:
        model = StockItem
        fields = "__all__"
        read_only_fields = (
            "id",
            "warehouse",
            "sku",
            "on_hand",
            "reserved",
            "damaged",
            "safety_stock",
            "reorder_point",
            "version",
            "source_label",
            "source_timestamp",
            "freshness_expires_at",
            "created_at",
            "updated_at",
        )


class StockEnsureSerializer(serializers.Serializer):  # type: ignore[misc]
    warehouse_id = serializers.UUIDField()
    sku_id = serializers.UUIDField()
    source_label = serializers.CharField(max_length=200)


class InventoryAdjustmentSerializer(serializers.Serializer):  # type: ignore[misc]
    stock_item_id = serializers.UUIDField()
    on_hand_delta = serializers.IntegerField(min_value=-1_000_000, max_value=1_000_000)
    damaged_delta = serializers.IntegerField(min_value=-1_000_000, max_value=1_000_000, default=0)
    reason_code = serializers.CharField(max_length=60)
    reference_type = serializers.CharField(max_length=60)
    reference_id = serializers.CharField(max_length=120)
    idempotency_key = serializers.CharField(max_length=128)
    source_label = serializers.CharField(max_length=200)
    source_timestamp = serializers.DateTimeField()


class InventoryJournalSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = InventoryJournal
        fields = "__all__"
        read_only_fields = (
            "id",
            "stock_item",
            "event_type",
            "on_hand_delta",
            "reserved_delta",
            "damaged_delta",
            "on_hand_after",
            "reserved_after",
            "damaged_after",
            "available_after",
            "reason_code",
            "reference_type",
            "reference_id",
            "idempotency_key",
            "source_label",
            "source_timestamp",
            "actor",
            "created_at",
        )


class SellerFeedSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = SellerFeed
        exclude = ("credentials_reference",)
        read_only_fields = (
            "id",
            "seller",
            "last_success_at",
            "consecutive_failures",
            "created_at",
            "updated_at",
        )


class FeedRunInputSerializer(serializers.Serializer):  # type: ignore[misc]
    idempotency_key = serializers.CharField(max_length=128)
    rows = serializers.ListField(child=serializers.DictField(), allow_empty=False, max_length=1000)


class SellerFeedRunSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = SellerFeedRun
        fields = "__all__"
        read_only_fields = (
            "id",
            "feed",
            "idempotency_key",
            "status",
            "received_rows",
            "applied_rows",
            "gap_rows",
            "error_rows",
            "checksum_sha256",
            "source_timestamp",
            "errors",
            "started_at",
            "completed_at",
        )


class SellerMemberSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = SellerMember
        fields = "__all__"
        read_only_fields = ("id", "seller", "accepted_at", "revoked_at", "created_at", "updated_at")


class MemberInviteSerializer(serializers.Serializer):  # type: ignore[misc]
    user_id = serializers.UUIDField()
    role = serializers.ChoiceField(choices=SellerMember.Role.choices)
    warehouse_scopes = serializers.ListField(child=serializers.UUIDField(), default=list)


class MarketplaceEvidenceInputSerializer(serializers.Serializer):  # type: ignore[misc]
    seller_id = serializers.UUIDField()
    evidence_type = serializers.ChoiceField(choices=AuthenticityEvidence.EvidenceType.choices)
    upload_id = serializers.UUIDField(required=False, allow_null=True)
    source_url = serializers.URLField(max_length=1000, required=False, allow_blank=True)
    invoice_reference = serializers.CharField(max_length=180, required=False, allow_blank=True)
    valid_from = serializers.DateTimeField()
    valid_to = serializers.DateTimeField(required=False, allow_null=True)

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        if not attrs.get("upload_id") and not attrs.get("source_url"):
            raise serializers.ValidationError("Upload or source URL evidence is required")
        return attrs


class AuthenticityEvidenceSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = AuthenticityEvidence
        exclude = ("invoice_reference_hash",)
        read_only_fields = (
            "id",
            "status",
            "reviewed_by",
            "reviewed_at",
            "review_note",
            "created_at",
            "updated_at",
        )


class CapabilityInputSerializer(serializers.Serializer):  # type: ignore[misc]
    scope_type = serializers.ChoiceField(choices=SellerCapability.ScopeType.choices)
    scope_id = serializers.UUIDField()
    evidence_id = serializers.UUIDField()
    valid_to = serializers.DateTimeField()
    reason = serializers.CharField(max_length=500)


class SellerCapabilitySerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = SellerCapability
        fields = "__all__"
        read_only_fields = (
            "id",
            "seller",
            "scope_type",
            "scope_id",
            "status",
            "evidence",
            "valid_from",
            "valid_to",
            "approved_by",
            "approved_at",
            "decision_reason",
            "created_at",
            "updated_at",
        )


class CatalogOfferGapSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = CatalogOfferGap
        fields = "__all__"
        read_only_fields = (
            "id",
            "seller",
            "feed_run",
            "external_sku",
            "barcode",
            "product_name",
            "source_payload",
            "status",
            "owner",
            "due_at",
            "resolution",
            "created_at",
            "updated_at",
        )


class CatalogChangeRequestSerializer(serializers.Serializer):  # type: ignore[misc]
    request_type = serializers.ChoiceField(choices=("brand", "sku"))
    brand_name = serializers.CharField(min_length=2, max_length=180)
    product_name = serializers.CharField(max_length=300, required=False, allow_blank=True)
    external_sku = serializers.CharField(max_length=180, required=False, allow_blank=True)
    barcode = serializers.CharField(max_length=120, required=False, allow_blank=True)
    source_url = serializers.URLField(max_length=1000, required=False, allow_blank=True)
    reason = serializers.CharField(min_length=10, max_length=1000)

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        if attrs["request_type"] == "sku" and not attrs.get("product_name"):
            raise serializers.ValidationError("Product name is required for an SKU request")
        return attrs


class AppealInputSerializer(serializers.Serializer):  # type: ignore[misc]
    reason = serializers.CharField(max_length=1000)


class SellerAppealInputSerializer(AppealInputSerializer):
    seller_id = serializers.UUIDField()


class SuspendSerializer(serializers.Serializer):  # type: ignore[misc]
    reason = serializers.CharField(min_length=10, max_length=500)


class AppealDecisionSerializer(serializers.Serializer):  # type: ignore[misc]
    decision = serializers.ChoiceField(choices=("upheld", "overturned"))
    note = serializers.CharField(min_length=10, max_length=1000)


class RevalidationSerializer(serializers.Serializer):  # type: ignore[misc]
    note = serializers.CharField(min_length=10, max_length=500)


class GapDecisionSerializer(serializers.Serializer):  # type: ignore[misc]
    status = serializers.ChoiceField(choices=("triaged", "resolved", "rejected"))
    resolution = serializers.CharField(min_length=5, max_length=500)
