from __future__ import annotations

from typing import Any

from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from discovery.models import (
    ComparisonSet,
    ContentEntry,
    ContentRevision,
    FollowSubscription,
    GoldenQuery,
    QuerySuggestion,
    SavedSearch,
    SearchGap,
    SearchIndexRun,
    SynonymRule,
    Wishlist,
)


class SearchResultSerializer(serializers.Serializer):  # type: ignore[misc]
    query = serializers.CharField()
    normalized_query = serializers.CharField()
    corrected_query = serializers.CharField(allow_null=True)
    count = serializers.IntegerField()
    limit = serializers.IntegerField()
    offset = serializers.IntegerField()
    results = serializers.ListField(child=serializers.DictField())
    facets = serializers.DictField()
    backend = serializers.CharField()
    degraded = serializers.BooleanField()
    took_ms = serializers.IntegerField()
    capabilities = serializers.DictField(child=serializers.BooleanField())


class AutocompleteItemSerializer(serializers.Serializer):  # type: ignore[misc]
    type = serializers.CharField()
    id = serializers.CharField()
    text = serializers.CharField()
    subtitle = serializers.CharField()
    url = serializers.CharField()
    image = serializers.CharField()
    sponsored = serializers.BooleanField()


class IdentifyInputSerializer(serializers.Serializer):  # type: ignore[misc]
    barcode = serializers.CharField(max_length=120, required=False, allow_blank=True)
    ocr_text = serializers.CharField(max_length=500, required=False, allow_blank=True)

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        if not attrs.get("barcode") and not attrs.get("ocr_text"):
            raise serializers.ValidationError("barcode or ocr_text is required")
        return attrs


class IdentifyResultSerializer(serializers.Serializer):  # type: ignore[misc]
    method = serializers.CharField()
    persisted_input = serializers.BooleanField()
    notice = serializers.CharField(required=False)
    matches = serializers.ListField(child=serializers.DictField())


class VisualIdentifyInputSerializer(serializers.Serializer):  # type: ignore[misc]
    image = serializers.FileField(max_length=240)

    def validate_image(self, value: Any) -> Any:
        allowed = {"image/jpeg", "image/png", "image/webp"}
        if getattr(value, "content_type", "") not in allowed:
            raise serializers.ValidationError("Only JPEG, PNG and WebP are accepted")
        return value


class CompareInputSerializer(serializers.Serializer):  # type: ignore[misc]
    products = serializers.ListField(
        child=serializers.SlugField(max_length=300), min_length=2, max_length=4
    )


class CompareResultSerializer(serializers.Serializer):  # type: ignore[misc]
    category = serializers.DictField()
    products = serializers.ListField(child=serializers.DictField())
    rows = serializers.ListField(child=serializers.DictField())
    source_notice = serializers.CharField()


class SearchEventInputSerializer(serializers.Serializer):  # type: ignore[misc]
    event_type = serializers.ChoiceField(
        choices=(
            "search",
            "zero_result",
            "suggestion",
            "filter",
            "click",
            "compare",
            "wishlist",
        )
    )
    analytics_consent = serializers.BooleanField()
    consent_version = serializers.CharField(max_length=40, required=False, allow_blank=True)
    session_id = serializers.CharField(max_length=200)
    query = serializers.CharField(max_length=500, required=False, allow_blank=True)
    filters = serializers.JSONField(required=False, default=dict)
    result_count = serializers.IntegerField(min_value=0, default=0)
    result_entity_type = serializers.CharField(max_length=24, required=False, allow_blank=True)
    result_entity_id = serializers.UUIDField(required=False, allow_null=True)
    position = serializers.IntegerField(min_value=1, required=False, allow_null=True)
    latency_ms = serializers.IntegerField(
        min_value=0, max_value=60000, required=False, allow_null=True
    )
    backend = serializers.CharField(max_length=24, required=False, allow_blank=True)
    metadata = serializers.JSONField(required=False, default=dict)


class SavedSearchSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = SavedSearch
        fields = (
            "id",
            "name",
            "query",
            "filters",
            "alert_opt_in",
            "frequency",
            "cooldown_hours",
            "last_notified_at",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "last_notified_at", "created_at", "updated_at")


class WishlistItemInputSerializer(serializers.Serializer):  # type: ignore[misc]
    product = serializers.UUIDField()
    sku = serializers.UUIDField(required=False, allow_null=True)
    note = serializers.CharField(max_length=300, required=False, allow_blank=True)


class WishlistSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    items = serializers.SerializerMethodField()

    class Meta:
        model = Wishlist
        fields = (
            "id",
            "name",
            "visibility",
            "share_token",
            "items",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "share_token", "items", "created_at", "updated_at")

    @extend_schema_field(serializers.ListField(child=serializers.DictField()))
    def get_items(self, obj: Wishlist) -> list[dict[str, Any]]:
        return [
            {
                "id": str(item.id),
                "product_id": str(item.product_id),
                "product_slug": item.product.slug,
                "product": item.product.canonical_name,
                "sku_id": str(item.sku_id) if item.sku_id else None,
                "sku": item.sku.name if item.sku else None,
                "note": item.note,
                "added_at": item.added_at,
            }
            for item in obj.items.select_related("product", "sku")
        ]


class FollowSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = FollowSubscription
        fields = "__all__"
        read_only_fields = ("id", "user", "created_at", "updated_at")


class RecentViewInputSerializer(serializers.Serializer):  # type: ignore[misc]
    product = serializers.UUIDField()


class SavedComparisonInputSerializer(serializers.Serializer):  # type: ignore[misc]
    name = serializers.CharField(max_length=120)
    products = serializers.ListField(
        child=serializers.SlugField(max_length=300), min_length=2, max_length=4
    )
    public = serializers.BooleanField(default=False)


class ComparisonSetSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    products = serializers.SerializerMethodField()

    class Meta:
        model = ComparisonSet
        fields = (
            "id",
            "name",
            "public",
            "share_token",
            "products",
            "created_at",
            "updated_at",
        )

    @extend_schema_field(serializers.ListField(child=serializers.DictField()))
    def get_products(self, obj: ComparisonSet) -> list[dict[str, Any]]:
        return [
            {
                "id": str(item.product_id),
                "slug": item.product.slug,
                "name": item.product.canonical_name,
                "position": item.position,
            }
            for item in obj.items.select_related("product")
        ]


class SynonymRuleSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = SynonymRule
        fields = "__all__"
        read_only_fields = (
            "id",
            "normalized_canonical",
            "normalized_terms",
            "owner",
            "reviewed_by",
            "reviewed_at",
            "created_at",
            "updated_at",
        )


class SearchGapSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = SearchGap
        fields = "__all__"
        read_only_fields = (
            "id",
            "locale",
            "query_fingerprint",
            "normalized_query",
            "sample_redacted",
            "occurrences",
            "last_seen_at",
            "created_at",
            "updated_at",
        )


class SearchGapTriageSerializer(serializers.Serializer):  # type: ignore[misc]
    gap_type = serializers.ChoiceField(choices=SearchGap.GapType.choices)
    status = serializers.ChoiceField(choices=SearchGap.Status.choices)
    severity = serializers.ChoiceField(choices=("low", "medium", "high", "critical"))
    owner = serializers.UUIDField(required=False, allow_null=True)
    resolution = serializers.CharField(required=False, allow_blank=True)
    linked_entity_type = serializers.CharField(max_length=24, required=False, allow_blank=True)
    linked_entity_id = serializers.UUIDField(required=False, allow_null=True)


class ContentEntrySerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = ContentEntry
        fields = "__all__"
        read_only_fields = (
            "id",
            "status",
            "published_revision",
            "owner",
            "created_at",
            "updated_at",
        )


class ContentRevisionInputSerializer(serializers.Serializer):  # type: ignore[misc]
    entry = serializers.UUIDField()
    title = serializers.CharField(max_length=300)
    excerpt = serializers.CharField(max_length=500)
    body = serializers.ListField(child=serializers.DictField(), allow_empty=False)
    seo_title = serializers.CharField(max_length=70)
    seo_description = serializers.CharField(max_length=180)
    canonical_path = serializers.CharField(max_length=500)
    schema_type = serializers.CharField(max_length=50, default="Article")
    source_label = serializers.CharField(max_length=240)
    source_url = serializers.URLField(max_length=1000, required=False, allow_blank=True)
    related_entities = serializers.ListField(child=serializers.DictField(), default=list)
    knowledge_eligible = serializers.BooleanField(default=True)
    change_summary = serializers.CharField(max_length=500)


class ContentRevisionSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = ContentRevision
        fields = "__all__"


class ReviewInputSerializer(serializers.Serializer):  # type: ignore[misc]
    approve = serializers.BooleanField()
    note = serializers.CharField(max_length=500)


class PublicContentSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    slug = serializers.SlugField()
    kind = serializers.CharField()
    locale = serializers.CharField()
    title = serializers.CharField()
    excerpt = serializers.CharField()
    body = serializers.ListField(child=serializers.DictField())
    seo_title = serializers.CharField()
    seo_description = serializers.CharField()
    canonical_path = serializers.CharField()
    schema_type = serializers.CharField()
    source_label = serializers.CharField()
    source_url = serializers.CharField()
    related_entities = serializers.ListField(child=serializers.DictField())
    revision = serializers.IntegerField()
    published_at = serializers.DateTimeField()
    next_review_at = serializers.DateTimeField(allow_null=True)


class QuerySuggestionSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = QuerySuggestion
        fields = "__all__"
        read_only_fields = ("id", "normalized_text", "created_at", "updated_at")


class SearchIndexRunSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = SearchIndexRun
        fields = "__all__"
        read_only_fields = (
            "id",
            "alias",
            "index_name",
            "backend",
            "status",
            "document_count",
            "source_count",
            "checksum_sha256",
            "mapping_version",
            "started_at",
            "completed_at",
            "initiated_by",
            "error",
        )


class GoldenQuerySerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = GoldenQuery
        fields = "__all__"


class RelevanceResultSerializer(serializers.Serializer):  # type: ignore[misc]
    passed = serializers.IntegerField()
    failed = serializers.IntegerField()
    total = serializers.IntegerField()
    score = serializers.FloatField()
    cases = serializers.ListField(child=serializers.DictField())
