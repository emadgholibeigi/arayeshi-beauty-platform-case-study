from __future__ import annotations

import uuid
from typing import Any

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q


class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class CoverageLevel(models.TextChoices):
    D0 = "D0", "Discovered"
    D1 = "D1", "Identity verified"
    D2 = "D2", "Enumerated"
    D3 = "D3", "Publishable"
    D4 = "D4", "Commerce ready"
    D5 = "D5", "Continuously monitored"


class Source(TimestampedModel):
    class Kind(models.TextChoices):
        OFFICIAL_BRAND = "official_brand", "Official brand"
        REGULATOR = "regulator", "Regulator"
        OFFICIAL_DISTRIBUTOR = "official_distributor", "Official distributor"
        PACKAGING = "packaging", "Packaging"
        LICENSED_PROVIDER = "licensed_provider", "Licensed provider"
        OPEN_DATA = "open_data", "Open data"
        EXPERT = "expert", "Expert"
        DEMO = "demo", "Synthetic demo"

    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        REVIEW = "review", "Legal review"
        PAUSED = "paused", "Paused"
        REVOKED = "revoked", "Revoked"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    name = models.CharField(max_length=200)
    kind = models.CharField(max_length=32, choices=Kind.choices)
    publisher = models.CharField(max_length=200)
    base_url = models.URLField(max_length=500)
    terms_url = models.URLField(max_length=500, blank=True)
    license_code = models.CharField(max_length=80)
    license_url = models.URLField(max_length=500, blank=True)
    usage_scope = models.JSONField(default=list)
    markets = models.JSONField(default=list)
    locales = models.JSONField(default=list)
    redistribution_allowed = models.BooleanField(default=False)
    attribution_required = models.BooleanField(default=True)
    automated_access_allowed = models.BooleanField(default=False)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.REVIEW)
    legal_notes = models.TextField(blank=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    next_review_at = models.DateTimeField(null=True, blank=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )

    class Meta:
        ordering = ("name",)


class SourceSnapshot(models.Model):
    class Status(models.TextChoices):
        FETCHED = "fetched", "Fetched"
        PARSED = "parsed", "Parsed"
        FAILED = "failed", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    source = models.ForeignKey(Source, related_name="snapshots", on_delete=models.PROTECT)
    external_id = models.CharField(max_length=240, blank=True)
    request_url = models.URLField(max_length=1000)
    fetched_at = models.DateTimeField(db_index=True)
    http_status = models.PositiveSmallIntegerField(default=200)
    content_type = models.CharField(max_length=120, default="application/json")
    checksum_sha256 = models.CharField(max_length=64)
    parser_name = models.CharField(max_length=120)
    parser_version = models.CharField(max_length=40)
    payload = models.JSONField(default=dict)
    license_code_at_fetch = models.CharField(max_length=80)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.FETCHED)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("source", "checksum_sha256"), name="catalog_source_snapshot_unique"
            )
        ]
        ordering = ("-fetched_at",)

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and SourceSnapshot.objects.filter(pk=self.pk).exists():
            raise ValueError("Source snapshots are immutable")
        super().save(*args, **kwargs)

    def delete(self, *args: Any, **kwargs: Any) -> tuple[int, dict[str, int]]:
        raise ValueError("Source snapshots cannot be deleted")


class Category(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=120, unique=True)
    slug = models.SlugField(max_length=160, unique=True)
    name_fa = models.CharField(max_length=180)
    name_en = models.CharField(max_length=180)
    description_fa = models.TextField(blank=True)
    parent = models.ForeignKey(
        "self", null=True, blank=True, related_name="children", on_delete=models.PROTECT
    )
    path = models.CharField(max_length=700, db_index=True)
    depth = models.PositiveSmallIntegerField(default=0)
    position = models.PositiveSmallIntegerField(default=0)
    active = models.BooleanField(default=True)
    source = models.ForeignKey(Source, null=True, blank=True, on_delete=models.PROTECT)

    class Meta:
        ordering = ("path", "position")


class CategoryClosure(models.Model):
    ancestor = models.ForeignKey(
        Category, related_name="closure_descendants", on_delete=models.CASCADE
    )
    descendant = models.ForeignKey(
        Category, related_name="closure_ancestors", on_delete=models.CASCADE
    )
    depth = models.PositiveSmallIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("ancestor", "descendant"), name="catalog_category_closure_unique"
            )
        ]


class AttributeDefinition(TimestampedModel):
    class DataType(models.TextChoices):
        TEXT = "text", "Text"
        NUMBER = "number", "Number"
        BOOLEAN = "boolean", "Boolean"
        ENUM = "enum", "Enum"
        MULTI_ENUM = "multi_enum", "Multi enum"
        COLOR = "color", "Color"
        QUANTITY = "quantity", "Quantity"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    category = models.ForeignKey(
        Category, related_name="attribute_definitions", on_delete=models.CASCADE
    )
    code = models.SlugField(max_length=100)
    label_fa = models.CharField(max_length=160)
    label_en = models.CharField(max_length=160)
    data_type = models.CharField(max_length=16, choices=DataType.choices)
    unit_code = models.CharField(max_length=30, blank=True)
    required_for_publish = models.BooleanField(default=False)
    sensitive = models.BooleanField(default=False)
    filterable = models.BooleanField(default=True)
    searchable = models.BooleanField(default=False)
    enum_options = models.JSONField(default=list)
    validation_rules = models.JSONField(default=dict)
    schema_version = models.PositiveSmallIntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("category", "code"), name="catalog_attribute_definition_unique"
            )
        ]
        ordering = ("category__path", "code")


class CatalogRevision(models.Model):
    class EntityType(models.TextChoices):
        BRAND = "brand", "Brand"
        PRODUCT = "product", "Product"
        SKU = "sku", "SKU"

    class State(models.TextChoices):
        DRAFT = "draft", "Draft"
        IN_REVIEW = "in_review", "In review"
        CHANGES_REQUESTED = "changes_requested", "Changes requested"
        APPROVED = "approved", "Approved"
        SCHEDULED = "scheduled", "Scheduled"
        PUBLISHED = "published", "Published"
        SUPERSEDED = "superseded", "Superseded"
        SUSPENDED = "suspended", "Suspended"
        ARCHIVED = "archived", "Archived"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    entity_type = models.CharField(max_length=16, choices=EntityType.choices)
    entity_id = models.UUIDField(db_index=True)
    revision_number = models.PositiveIntegerField()
    based_on = models.ForeignKey(
        "self", null=True, blank=True, related_name="derived_revisions", on_delete=models.PROTECT
    )
    state = models.CharField(max_length=24, choices=State.choices, default=State.DRAFT)
    data = models.JSONField(default=dict)
    change_summary = models.CharField(max_length=500)
    content_hash = models.CharField(max_length=64)
    validation_report = models.JSONField(default=dict)
    completeness_score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    conflict_status = models.CharField(max_length=24, default="clear")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="catalog_revisions", on_delete=models.PROTECT
    )
    submitted_at = models.DateTimeField(null=True, blank=True)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="catalog_reviews",
        on_delete=models.PROTECT,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    review_note = models.CharField(max_length=500, blank=True)
    scheduled_at = models.DateTimeField(null=True, blank=True)
    published_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="catalog_publications",
        on_delete=models.PROTECT,
    )
    published_at = models.DateTimeField(null=True, blank=True)
    lock_version = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("entity_type", "entity_id", "revision_number"),
                name="catalog_revision_sequence_unique",
            )
        ]
        ordering = ("-created_at",)


class RevisionEvidence(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    revision = models.ForeignKey(CatalogRevision, related_name="evidence", on_delete=models.CASCADE)
    source = models.ForeignKey(Source, on_delete=models.PROTECT)
    snapshot = models.ForeignKey(SourceSnapshot, null=True, blank=True, on_delete=models.PROTECT)
    source_url = models.URLField(max_length=1000)
    publisher = models.CharField(max_length=200)
    market = models.CharField(max_length=2, blank=True)
    locale = models.CharField(max_length=15, default="en")
    field_paths = models.JSONField(default=list)
    excerpt = models.TextField(blank=True)
    observed_at = models.DateTimeField()
    valid_from = models.DateTimeField(null=True, blank=True)
    valid_until = models.DateTimeField(null=True, blank=True)
    license_confirmed = models.BooleanField(default=False)
    conflict_status = models.CharField(max_length=24, default="clear")


class Brand(TimestampedModel):
    class Status(models.TextChoices):
        CANDIDATE = "candidate", "Candidate"
        ACTIVE = "active", "Active"
        INACTIVE = "inactive", "Inactive"
        MERGED = "merged", "Merged"
        REJECTED = "rejected", "Rejected"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    canonical_name = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True)
    name_fa = models.CharField(max_length=220, blank=True)
    country_code = models.CharField(max_length=2, blank=True)
    official_website = models.URLField(max_length=500, blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.CANDIDATE)
    coverage_level = models.CharField(
        max_length=2, choices=CoverageLevel.choices, default=CoverageLevel.D0
    )
    source = models.ForeignKey(Source, on_delete=models.PROTECT)
    source_external_id = models.CharField(max_length=240)
    source_checked_at = models.DateTimeField(null=True, blank=True)
    next_review_at = models.DateTimeField(null=True, blank=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    merged_into = models.ForeignKey(
        "self", null=True, blank=True, related_name="merged_brands", on_delete=models.PROTECT
    )
    published_revision = models.ForeignKey(
        CatalogRevision,
        null=True,
        blank=True,
        related_name="published_brands",
        on_delete=models.PROTECT,
    )
    is_demo = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("source", "source_external_id"), name="catalog_brand_source_identity_unique"
            )
        ]
        ordering = ("canonical_name",)


class ProductLine(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    brand = models.ForeignKey(Brand, related_name="lines", on_delete=models.PROTECT)
    name = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240)
    collection_name = models.CharField(max_length=220, blank=True)
    source = models.ForeignKey(Source, on_delete=models.PROTECT)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("brand", "slug"), name="catalog_product_line_unique")
        ]


class Product(TimestampedModel):
    class Lifecycle(models.TextChoices):
        ACTIVE = "active", "Active"
        REFORMULATED = "reformulated", "Reformulated"
        RENAMED = "renamed", "Renamed"
        DISCONTINUED = "discontinued", "Discontinued"
        RECALLED = "recalled", "Recalled"
        REGION_LIMITED = "region_limited", "Region limited"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    brand = models.ForeignKey(Brand, related_name="products", on_delete=models.PROTECT)
    line = models.ForeignKey(
        ProductLine, null=True, blank=True, related_name="products", on_delete=models.PROTECT
    )
    category = models.ForeignKey(Category, related_name="products", on_delete=models.PROTECT)
    canonical_name = models.CharField(max_length=280)
    slug = models.SlugField(max_length=300, unique=True)
    lifecycle = models.CharField(max_length=24, choices=Lifecycle.choices, default=Lifecycle.ACTIVE)
    coverage_level = models.CharField(
        max_length=2, choices=CoverageLevel.choices, default=CoverageLevel.D0
    )
    source_checked_at = models.DateTimeField(null=True, blank=True)
    next_review_at = models.DateTimeField(null=True, blank=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    published_revision = models.ForeignKey(
        CatalogRevision,
        null=True,
        blank=True,
        related_name="published_products",
        on_delete=models.PROTECT,
    )
    merged_into = models.ForeignKey(
        "self", null=True, blank=True, related_name="merged_products", on_delete=models.PROTECT
    )
    is_demo = models.BooleanField(default=False)

    class Meta:
        ordering = ("brand__canonical_name", "canonical_name")


class ProductMarket(TimestampedModel):
    product = models.ForeignKey(Product, related_name="markets", on_delete=models.CASCADE)
    country_code = models.CharField(max_length=2)
    status = models.CharField(max_length=24, default="active")
    official_url = models.URLField(max_length=1000)
    responsible_party = models.CharField(max_length=240, blank=True)
    source = models.ForeignKey(Source, on_delete=models.PROTECT)
    first_seen_at = models.DateTimeField()
    last_seen_at = models.DateTimeField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("product", "country_code"), name="catalog_market_unique"
            )
        ]


class SKU(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, related_name="skus", on_delete=models.PROTECT)
    code = models.CharField(max_length=120)
    name = models.CharField(max_length=280)
    gtin = models.CharField(max_length=14, blank=True, db_index=True)
    mpn = models.CharField(max_length=120, blank=True)
    shade_code = models.CharField(max_length=80, blank=True)
    shade_name = models.CharField(max_length=160, blank=True)
    quantity_value = models.DecimalField(max_digits=12, decimal_places=3, null=True, blank=True)
    quantity_unit = models.CharField(max_length=20, blank=True)
    weight_grams = models.PositiveIntegerField(default=0)
    length_mm = models.PositiveIntegerField(default=0)
    width_mm = models.PositiveIntegerField(default=0)
    height_mm = models.PositiveIntegerField(default=0)
    fragile = models.BooleanField(default=False)
    temperature_controlled = models.BooleanField(default=False)
    market = models.CharField(max_length=2, blank=True)
    lifecycle = models.CharField(
        max_length=24, choices=Product.Lifecycle.choices, default=Product.Lifecycle.ACTIVE
    )
    source = models.ForeignKey(Source, on_delete=models.PROTECT)
    published_revision = models.ForeignKey(
        CatalogRevision,
        null=True,
        blank=True,
        related_name="published_skus",
        on_delete=models.PROTECT,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("product", "code"), name="catalog_sku_code_unique"),
            models.UniqueConstraint(
                fields=("gtin", "market"),
                condition=~Q(gtin=""),
                name="catalog_sku_gtin_market_unique",
            ),
        ]


class CatalogName(TimestampedModel):
    class Kind(models.TextChoices):
        TRANSLATION = "translation", "Translation"
        ALIAS = "alias", "Alias"
        TRANSLITERATION = "transliteration", "Transliteration"
        PREVIOUS = "previous", "Previous name"

    entity_type = models.CharField(max_length=16, choices=CatalogRevision.EntityType.choices)
    entity_id = models.UUIDField(db_index=True)
    locale = models.CharField(max_length=15)
    kind = models.CharField(max_length=20, choices=Kind.choices)
    value = models.CharField(max_length=300)
    normalized_value = models.CharField(max_length=300, db_index=True)
    machine_generated = models.BooleanField(default=False)
    status = models.CharField(max_length=20, default="draft")
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.PROTECT
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("entity_type", "entity_id", "locale", "kind", "normalized_value"),
                name="catalog_name_unique",
            )
        ]


class ProductAttributeValue(TimestampedModel):
    product = models.ForeignKey(Product, related_name="attribute_values", on_delete=models.CASCADE)
    sku = models.ForeignKey(
        SKU, null=True, blank=True, related_name="attribute_values", on_delete=models.CASCADE
    )
    definition = models.ForeignKey(AttributeDefinition, on_delete=models.PROTECT)
    value = models.JSONField()
    source = models.ForeignKey(Source, on_delete=models.PROTECT)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("product", "sku", "definition"), name="catalog_attribute_value_unique"
            )
        ]


class Ingredient(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    inci_name = models.CharField(max_length=240, unique=True)
    common_name_fa = models.CharField(max_length=240, blank=True)
    cas_numbers = models.JSONField(default=list)
    ec_numbers = models.JSONField(default=list)
    synonyms = models.JSONField(default=list)
    functions = models.JSONField(default=list)
    safety_note = models.TextField(blank=True)
    regulatory_note = models.TextField(blank=True)
    source = models.ForeignKey(Source, on_delete=models.PROTECT)
    source_url = models.URLField(max_length=1000)
    source_checked_at = models.DateTimeField()


class Formula(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, related_name="formulas", on_delete=models.CASCADE)
    sku = models.ForeignKey(
        SKU, null=True, blank=True, related_name="formulas", on_delete=models.CASCADE
    )
    market = models.CharField(max_length=2, blank=True)
    version_label = models.CharField(max_length=100)
    effective_from = models.DateField(null=True, blank=True)
    effective_until = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=24, default="current")
    packaging_check_required = models.BooleanField(default=True)
    source = models.ForeignKey(Source, on_delete=models.PROTECT)
    source_url = models.URLField(max_length=1000)


class FormulaIngredient(models.Model):
    formula = models.ForeignKey(Formula, related_name="items", on_delete=models.CASCADE)
    ingredient = models.ForeignKey(
        Ingredient, related_name="formula_items", on_delete=models.PROTECT
    )
    position = models.PositiveSmallIntegerField()
    concentration_text = models.CharField(max_length=80, blank=True)
    may_contain = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("formula", "position"), name="catalog_formula_position_unique"
            )
        ]
        ordering = ("position",)


class Claim(TimestampedModel):
    class Kind(models.TextChoices):
        OFFICIAL = "official", "Official claim"
        USAGE = "usage", "Usage"
        WARNING = "warning", "Warning"
        CERTIFICATE = "certificate", "Certificate"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, related_name="claims", on_delete=models.CASCADE)
    sku = models.ForeignKey(
        SKU, null=True, blank=True, related_name="claims", on_delete=models.CASCADE
    )
    kind = models.CharField(max_length=20, choices=Kind.choices)
    text = models.TextField()
    locale = models.CharField(max_length=15)
    market = models.CharField(max_length=2, blank=True)
    source = models.ForeignKey(Source, on_delete=models.PROTECT)
    source_url = models.URLField(max_length=1000)
    observed_at = models.DateTimeField()
    valid_until = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=24, default="verified")


class MediaAsset(TimestampedModel):
    class Status(models.TextChoices):
        QUARANTINED = "quarantined", "Quarantined"
        APPROVED = "approved", "Approved"
        EXPIRED = "expired", "Expired"
        TAKEDOWN = "takedown", "Takedown"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    entity_type = models.CharField(max_length=16, choices=CatalogRevision.EntityType.choices)
    entity_id = models.UUIDField(db_index=True)
    kind = models.CharField(max_length=24, default="packshot")
    source = models.ForeignKey(Source, on_delete=models.PROTECT)
    original_url = models.URLField(max_length=1000)
    storage_key = models.CharField(max_length=500, blank=True)
    checksum_sha256 = models.CharField(max_length=64)
    alt_fa = models.CharField(max_length=300)
    alt_en = models.CharField(max_length=300, blank=True)
    aspect_ratio = models.CharField(max_length=20, blank=True)
    dominant_color = models.CharField(max_length=9, blank=True)
    position = models.PositiveSmallIntegerField(default=0)
    license_code = models.CharField(max_length=80)
    license_url = models.URLField(max_length=500, blank=True)
    attribution = models.CharField(max_length=400, blank=True)
    territories = models.JSONField(default=list)
    rights_expires_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.QUARANTINED)
    rights_verified_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.PROTECT
    )
    rights_verified_at = models.DateTimeField(null=True, blank=True)


class EntityCandidate(TimestampedModel):
    class Status(models.TextChoices):
        NEW = "new", "New"
        MATCHED = "matched", "Matched"
        NEEDS_REVIEW = "needs_review", "Needs review"
        ACCEPTED = "accepted", "Accepted"
        REJECTED = "rejected", "Rejected"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    source = models.ForeignKey(Source, on_delete=models.PROTECT)
    snapshot = models.ForeignKey(SourceSnapshot, null=True, blank=True, on_delete=models.PROTECT)
    external_id = models.CharField(max_length=240)
    entity_type = models.CharField(max_length=16, choices=CatalogRevision.EntityType.choices)
    proposed_data = models.JSONField(default=dict)
    normalized_name = models.CharField(max_length=300, db_index=True)
    matched_entity_id = models.UUIDField(null=True, blank=True)
    match_score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.NEW)
    coverage_level = models.CharField(
        max_length=2, choices=CoverageLevel.choices, default=CoverageLevel.D0
    )
    market = models.CharField(max_length=2, blank=True)
    freshness_due_at = models.DateTimeField(null=True, blank=True)
    conflict_status = models.CharField(max_length=24, default="clear")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("source", "entity_type", "external_id"),
                name="catalog_entity_candidate_source_unique",
            )
        ]


class ConnectorDefinition(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=100, unique=True)
    source = models.ForeignKey(Source, on_delete=models.PROTECT)
    method = models.CharField(max_length=20)
    parser_name = models.CharField(max_length=120)
    parser_version = models.CharField(max_length=40)
    mapping = models.JSONField(default=dict)
    config_schema = models.JSONField(default=dict)
    active = models.BooleanField(default=True)


class ImportBatch(TimestampedModel):
    class Mode(models.TextChoices):
        DRY_RUN = "dry_run", "Dry run"
        APPLY = "apply", "Apply"

    class Status(models.TextChoices):
        VALIDATING = "validating", "Validating"
        READY = "ready", "Ready"
        APPLIED = "applied", "Applied"
        FAILED = "failed", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    connector = models.ForeignKey(ConnectorDefinition, on_delete=models.PROTECT)
    mode = models.CharField(max_length=16, choices=Mode.choices, default=Mode.DRY_RUN)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.VALIDATING)
    filename = models.CharField(max_length=240, blank=True)
    checksum_sha256 = models.CharField(max_length=64)
    total_rows = models.PositiveIntegerField(default=0)
    valid_rows = models.PositiveIntegerField(default=0)
    warning_rows = models.PositiveIntegerField(default=0)
    error_rows = models.PositiveIntegerField(default=0)
    initiated_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    applied_at = models.DateTimeField(null=True, blank=True)


class ImportRow(models.Model):
    class Status(models.TextChoices):
        VALID = "valid", "Valid"
        WARNING = "warning", "Warning"
        ERROR = "error", "Error"
        APPLIED = "applied", "Applied"

    batch = models.ForeignKey(ImportBatch, related_name="rows", on_delete=models.CASCADE)
    row_number = models.PositiveIntegerField()
    external_id = models.CharField(max_length=240, blank=True)
    entity_type = models.CharField(max_length=16, blank=True)
    raw_data = models.JSONField(default=dict)
    normalized_data = models.JSONField(default=dict)
    status = models.CharField(max_length=16, choices=Status.choices)
    issues = models.JSONField(default=list)
    candidate = models.ForeignKey(EntityCandidate, null=True, blank=True, on_delete=models.SET_NULL)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("batch", "row_number"), name="catalog_import_row_unique"
            )
        ]
        ordering = ("row_number",)


class DuplicateCandidate(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    entity_type = models.CharField(max_length=16, choices=CatalogRevision.EntityType.choices)
    source_entity_id = models.UUIDField()
    target_entity_id = models.UUIDField()
    score = models.DecimalField(max_digits=5, decimal_places=2)
    reasons = models.JSONField(default=list)
    status = models.CharField(max_length=24, default="pending")
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.PROTECT
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("entity_type", "source_entity_id", "target_entity_id"),
                name="catalog_duplicate_candidate_unique",
            ),
            models.CheckConstraint(
                condition=~Q(source_entity_id=models.F("target_entity_id")),
                name="catalog_duplicate_not_self",
            ),
        ]


class CatalogMerge(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    entity_type = models.CharField(max_length=16, choices=CatalogRevision.EntityType.choices)
    source_entity_id = models.UUIDField()
    target_entity_id = models.UUIDField()
    before_snapshot = models.JSONField(default=dict)
    moved_relations = models.JSONField(default=dict)
    reason = models.CharField(max_length=500)
    merged_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)


class RecallNotice(TimestampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        ACTIVE = "active", "Active"
        CLOSED = "closed", "Closed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    reference = models.CharField(max_length=180, unique=True)
    authority = models.CharField(max_length=240)
    jurisdiction = models.CharField(max_length=2)
    title = models.CharField(max_length=300)
    description = models.TextField()
    severity = models.CharField(max_length=20)
    consumer_action = models.TextField()
    source = models.ForeignKey(Source, on_delete=models.PROTECT)
    source_url = models.URLField(max_length=1000)
    published_at = models.DateTimeField()
    effective_at = models.DateTimeField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.DRAFT)
    activated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.PROTECT
    )
    products = models.ManyToManyField(Product, related_name="recalls", blank=True)
    skus = models.ManyToManyField(SKU, related_name="recalls", blank=True)
    batches = models.JSONField(default=list)


class QualityIssue(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    entity_type = models.CharField(max_length=24)
    entity_id = models.UUIDField()
    rule_code = models.CharField(max_length=100)
    field_path = models.CharField(max_length=240, blank=True)
    severity = models.CharField(max_length=16)
    message = models.CharField(max_length=500)
    status = models.CharField(max_length=20, default="open")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    due_at = models.DateTimeField(null=True, blank=True)


class CatalogProjection(TimestampedModel):
    class Target(models.TextChoices):
        PUBLIC = "public", "Public read model"
        SEARCH = "search", "Search staging"
        RAG = "rag", "RAG staging"

    entity_type = models.CharField(max_length=16, choices=CatalogRevision.EntityType.choices)
    entity_id = models.UUIDField()
    target = models.CharField(max_length=16, choices=Target.choices)
    revision = models.ForeignKey(CatalogRevision, on_delete=models.CASCADE)
    document = models.JSONField(default=dict)
    document_hash = models.CharField(max_length=64)
    status = models.CharField(max_length=20, default="ready")

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("entity_type", "entity_id", "target"), name="catalog_projection_unique"
            )
        ]


class CatalogChangeProposal(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    requester = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    entity_type = models.CharField(max_length=16, choices=CatalogRevision.EntityType.choices)
    entity_id = models.UUIDField(null=True, blank=True)
    proposal_type = models.CharField(max_length=24, default="correction")
    requested_data = models.JSONField(default=dict)
    evidence_urls = models.JSONField(default=list)
    status = models.CharField(max_length=24, default="submitted")
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="catalog_proposals_assigned",
        on_delete=models.SET_NULL,
    )
    decision_reason = models.CharField(max_length=500, blank=True)

    def clean(self) -> None:
        if not self.entity_id and self.proposal_type == "correction":
            raise ValidationError("A correction must target an existing entity")
