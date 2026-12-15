from __future__ import annotations

from typing import Any

from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from catalog.models import (
    SKU,
    AttributeDefinition,
    Brand,
    CatalogRevision,
    Category,
    ConnectorDefinition,
    ImportBatch,
    MediaAsset,
    Product,
    RecallNotice,
    Source,
)


class SourceSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = Source
        fields = (
            "id",
            "code",
            "name",
            "kind",
            "publisher",
            "base_url",
            "terms_url",
            "license_code",
            "license_url",
            "usage_scope",
            "markets",
            "locales",
            "redistribution_allowed",
            "attribution_required",
            "automated_access_allowed",
            "status",
            "legal_notes",
            "reviewed_at",
            "next_review_at",
        )
        read_only_fields = ("id",)


class CategorySerializer(serializers.ModelSerializer):  # type: ignore[misc]
    parent_code = serializers.CharField(source="parent.code", read_only=True)
    product_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = (
            "id",
            "code",
            "slug",
            "name_fa",
            "name_en",
            "description_fa",
            "parent",
            "parent_code",
            "path",
            "depth",
            "position",
            "active",
            "source",
            "product_count",
        )
        read_only_fields = ("id", "path", "depth", "product_count", "parent_code")

    def get_product_count(self, obj: Category) -> int:
        return obj.products.filter(published_revision__isnull=False).count()


class AttributeDefinitionSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = AttributeDefinition
        fields = "__all__"
        read_only_fields = ("id", "created_at", "updated_at")


class BrandMasterSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = Brand
        fields = (
            "id",
            "canonical_name",
            "slug",
            "name_fa",
            "country_code",
            "official_website",
            "status",
            "coverage_level",
            "source",
            "source_external_id",
            "source_checked_at",
            "next_review_at",
            "owner",
            "merged_into",
            "published_revision",
            "is_demo",
        )
        read_only_fields = ("id", "published_revision", "merged_into")


class ProductMasterSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = Product
        fields = (
            "id",
            "brand",
            "line",
            "category",
            "canonical_name",
            "slug",
            "lifecycle",
            "coverage_level",
            "source_checked_at",
            "next_review_at",
            "owner",
            "merged_into",
            "published_revision",
            "is_demo",
        )
        read_only_fields = ("id", "published_revision", "merged_into")


class SKUMasterSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = SKU
        fields = "__all__"
        read_only_fields = ("id", "published_revision", "created_at", "updated_at")


class EvidenceInputSerializer(serializers.Serializer):  # type: ignore[misc]
    source = serializers.PrimaryKeyRelatedField(queryset=Source.objects.all())
    snapshot = serializers.UUIDField(required=False, allow_null=True)
    source_url = serializers.URLField(max_length=1000)
    publisher = serializers.CharField(max_length=200)
    market = serializers.CharField(max_length=2, required=False, allow_blank=True)
    locale = serializers.CharField(max_length=15, default="en")
    field_paths = serializers.ListField(child=serializers.CharField(), allow_empty=False)
    excerpt = serializers.CharField(required=False, allow_blank=True)
    observed_at = serializers.DateTimeField()
    valid_from = serializers.DateTimeField(required=False, allow_null=True)
    valid_until = serializers.DateTimeField(required=False, allow_null=True)
    license_confirmed = serializers.BooleanField(default=False)
    conflict_status = serializers.CharField(max_length=24, default="clear")


class RevisionCreateSerializer(serializers.Serializer):  # type: ignore[misc]
    entity_type = serializers.ChoiceField(choices=CatalogRevision.EntityType.choices)
    entity_id = serializers.UUIDField()
    data = serializers.JSONField()
    change_summary = serializers.CharField(max_length=500)
    evidence = EvidenceInputSerializer(many=True, allow_empty=False)


class RevisionSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    evidence = serializers.SerializerMethodField()
    author = serializers.CharField(source="created_by_id", read_only=True)
    reviewer = serializers.CharField(source="reviewed_by_id", read_only=True)
    publisher = serializers.CharField(source="published_by_id", read_only=True)

    class Meta:
        model = CatalogRevision
        fields = (
            "id",
            "entity_type",
            "entity_id",
            "revision_number",
            "based_on",
            "state",
            "data",
            "change_summary",
            "content_hash",
            "validation_report",
            "completeness_score",
            "conflict_status",
            "author",
            "submitted_at",
            "reviewer",
            "reviewed_at",
            "review_note",
            "scheduled_at",
            "publisher",
            "published_at",
            "lock_version",
            "evidence",
            "created_at",
            "updated_at",
        )

    @extend_schema_field(serializers.ListField(child=serializers.DictField()))
    def get_evidence(self, obj: CatalogRevision) -> list[dict[str, Any]]:
        return [
            {
                "id": str(item.id),
                "source_id": str(item.source_id),
                "source": item.source.name,
                "source_url": item.source_url,
                "publisher": item.publisher,
                "market": item.market,
                "locale": item.locale,
                "field_paths": item.field_paths,
                "observed_at": item.observed_at,
                "license_confirmed": item.license_confirmed,
                "snapshot_id": str(item.snapshot_id) if item.snapshot_id else None,
            }
            for item in obj.evidence.select_related("source")
        ]


class ReviewActionSerializer(serializers.Serializer):  # type: ignore[misc]
    approve = serializers.BooleanField()
    note = serializers.CharField(max_length=500)


class ReasonSerializer(serializers.Serializer):  # type: ignore[misc]
    reason = serializers.CharField(max_length=500)


class ImportStageSerializer(serializers.Serializer):  # type: ignore[misc]
    connector = serializers.PrimaryKeyRelatedField(queryset=ConnectorDefinition.objects.all())
    filename = serializers.CharField(max_length=240)
    rows = serializers.ListField(child=serializers.DictField(), allow_empty=False, max_length=5000)


class ImportBatchSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    rows = serializers.SerializerMethodField()

    class Meta:
        model = ImportBatch
        fields = (
            "id",
            "connector",
            "mode",
            "status",
            "filename",
            "checksum_sha256",
            "total_rows",
            "valid_rows",
            "warning_rows",
            "error_rows",
            "initiated_by",
            "applied_at",
            "created_at",
            "rows",
        )

    @extend_schema_field(serializers.ListField(child=serializers.DictField()))
    def get_rows(self, obj: ImportBatch) -> list[dict[str, Any]]:
        return [
            {
                "row_number": row.row_number,
                "external_id": row.external_id,
                "entity_type": row.entity_type,
                "normalized_data": row.normalized_data,
                "status": row.status,
                "issues": row.issues,
                "candidate_id": str(row.candidate_id) if row.candidate_id else None,
            }
            for row in obj.rows.all()[:200]
        ]


class MediaAssetSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = MediaAsset
        fields = "__all__"
        read_only_fields = (
            "id",
            "status",
            "rights_verified_by",
            "rights_verified_at",
            "created_at",
            "updated_at",
        )


class RecallSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = RecallNotice
        fields = "__all__"
        read_only_fields = ("id", "status", "activated_by", "created_at", "updated_at")


class ProposalSerializer(serializers.Serializer):  # type: ignore[misc]
    entity_type = serializers.ChoiceField(choices=CatalogRevision.EntityType.choices)
    entity_id = serializers.UUIDField(required=False, allow_null=True)
    proposal_type = serializers.ChoiceField(
        choices=("correction", "new_brand", "new_product", "new_sku"), default="correction"
    )
    requested_data = serializers.JSONField()
    evidence_urls = serializers.ListField(child=serializers.URLField(), allow_empty=False)

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        if attrs["proposal_type"] == "correction" and not attrs.get("entity_id"):
            raise serializers.ValidationError("A correction must target an existing entity")
        return attrs


class PublicDocumentSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    slug = serializers.CharField()
    name = serializers.JSONField()
    coverage_level = serializers.CharField(required=False)


class PublicListSerializer(serializers.Serializer):  # type: ignore[misc]
    count = serializers.IntegerField()
    next_offset = serializers.IntegerField(allow_null=True)
    results = serializers.ListField(child=serializers.DictField())


class DashboardSerializer(serializers.Serializer):  # type: ignore[misc]
    coverage = serializers.DictField()
    quality = serializers.DictField()
    queues = serializers.DictField()
    sources = serializers.DictField()
    imports = serializers.DictField()


class QueueSerializer(serializers.Serializer):  # type: ignore[misc]
    counts = serializers.DictField(child=serializers.IntegerField())
    candidates = serializers.ListField(child=serializers.DictField())
    revisions = RevisionSerializer(many=True)
    quality_issues = serializers.ListField(child=serializers.DictField())


class MergeResultSerializer(serializers.Serializer):  # type: ignore[misc]
    merge_id = serializers.UUIDField()
    status = serializers.CharField()


class ProposalResultSerializer(serializers.Serializer):  # type: ignore[misc]
    id = serializers.UUIDField()
    status = serializers.CharField()


class SourceSuspensionResultSerializer(serializers.Serializer):  # type: ignore[misc]
    source_id = serializers.UUIDField()
    status = serializers.CharField()
    affected_revisions = serializers.IntegerField()
