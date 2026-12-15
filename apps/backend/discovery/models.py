from __future__ import annotations

import uuid
from typing import Any

from django.conf import settings
from django.db import models
from django.db.models import Q

from catalog.models import SKU, Product, TimestampedModel


class SynonymRule(TimestampedModel):
    class Kind(models.TextChoices):
        EQUIVALENT = "equivalent", "Equivalent"
        TYPO = "typo", "Typo"
        TRANSLITERATION = "transliteration", "Transliteration"
        LOCAL_NAME = "local_name", "Local name"

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        ACTIVE = "active", "Active"
        SUSPENDED = "suspended", "Suspended"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    locale = models.CharField(max_length=15, default="fa-IR")
    canonical = models.CharField(max_length=240)
    normalized_canonical = models.CharField(max_length=240, db_index=True)
    terms = models.JSONField(default=list)
    normalized_terms = models.JSONField(default=list)
    kind = models.CharField(max_length=20, choices=Kind.choices)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.DRAFT)
    source_label = models.CharField(max_length=240)
    source_url = models.URLField(max_length=1000, blank=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="owned_synonym_rules",
        on_delete=models.SET_NULL,
    )
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="reviewed_synonym_rules",
        on_delete=models.PROTECT,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("locale", "normalized_canonical", "kind"),
                name="discovery_synonym_rule_unique",
            )
        ]
        ordering = ("locale", "normalized_canonical")


class QuerySuggestion(TimestampedModel):
    class Kind(models.TextChoices):
        QUERY = "query", "Query"
        CAMPAIGN = "campaign", "Campaign"
        EDITORIAL = "editorial", "Editorial"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    locale = models.CharField(max_length=15, default="fa-IR")
    text = models.CharField(max_length=240)
    normalized_text = models.CharField(max_length=240, db_index=True)
    kind = models.CharField(max_length=16, choices=Kind.choices, default=Kind.QUERY)
    destination = models.CharField(max_length=500, blank=True)
    weight = models.PositiveIntegerField(default=100)
    active = models.BooleanField(default=True)
    sponsored = models.BooleanField(default=False)
    source_label = models.CharField(max_length=240)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("locale", "normalized_text", "kind"),
                name="discovery_query_suggestion_unique",
            )
        ]
        ordering = ("-weight", "text")


class SearchEvent(models.Model):
    class EventType(models.TextChoices):
        SEARCH = "search", "Search"
        ZERO_RESULT = "zero_result", "Zero result"
        SUGGESTION = "suggestion", "Suggestion selected"
        FILTER = "filter", "Filter"
        CLICK = "click", "Result click"
        COMPARE = "compare", "Compare"
        WISHLIST = "wishlist", "Wishlist"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    occurred_at = models.DateTimeField(auto_now_add=True, db_index=True)
    event_type = models.CharField(max_length=20, choices=EventType.choices, db_index=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    session_hash = models.CharField(max_length=64, db_index=True)
    locale = models.CharField(max_length=15, default="fa-IR")
    query_redacted = models.CharField(max_length=300, blank=True)
    query_fingerprint = models.CharField(max_length=64, blank=True, db_index=True)
    filters = models.JSONField(default=dict)
    result_count = models.PositiveIntegerField(default=0)
    result_entity_type = models.CharField(max_length=24, blank=True)
    result_entity_id = models.UUIDField(null=True, blank=True)
    position = models.PositiveIntegerField(null=True, blank=True)
    latency_ms = models.PositiveIntegerField(null=True, blank=True)
    backend = models.CharField(max_length=24, blank=True)
    consent_version = models.CharField(max_length=40)
    metadata = models.JSONField(default=dict)
    retention_expires_at = models.DateTimeField(db_index=True)

    class Meta:
        ordering = ("-occurred_at",)

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and SearchEvent.objects.filter(pk=self.pk).exists():
            raise ValueError("Search events are immutable")
        super().save(*args, **kwargs)

    def delete(self, *args: Any, **kwargs: Any) -> tuple[int, dict[str, int]]:
        raise ValueError("Search events are retention-managed and cannot be deleted directly")


class SearchGap(TimestampedModel):
    class GapType(models.TextChoices):
        UNCLASSIFIED = "unclassified", "Unclassified"
        SYNONYM = "synonym", "Synonym gap"
        CATALOG = "catalog", "Catalog gap"
        SOURCING = "sourcing", "Sourcing candidate"
        INVALID = "invalid", "Invalid or unsafe query"

    class Status(models.TextChoices):
        OPEN = "open", "Open"
        TRIAGED = "triaged", "Triaged"
        RESOLVED = "resolved", "Resolved"
        DISMISSED = "dismissed", "Dismissed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    locale = models.CharField(max_length=15, default="fa-IR")
    query_fingerprint = models.CharField(max_length=64)
    normalized_query = models.CharField(max_length=300)
    sample_redacted = models.CharField(max_length=300)
    occurrences = models.PositiveIntegerField(default=1)
    gap_type = models.CharField(
        max_length=20, choices=GapType.choices, default=GapType.UNCLASSIFIED
    )
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.OPEN)
    severity = models.CharField(max_length=16, default="medium")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    due_at = models.DateTimeField()
    last_seen_at = models.DateTimeField()
    resolution = models.TextField(blank=True)
    linked_entity_type = models.CharField(max_length=24, blank=True)
    linked_entity_id = models.UUIDField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("locale", "query_fingerprint"), name="discovery_search_gap_unique"
            )
        ]
        ordering = ("-occurrences", "due_at")


class SavedSearch(TimestampedModel):
    class Frequency(models.TextChoices):
        IMMEDIATE = "immediate", "Immediate"
        DAILY = "daily", "Daily"
        WEEKLY = "weekly", "Weekly"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="saved_searches", on_delete=models.CASCADE
    )
    name = models.CharField(max_length=120)
    query = models.CharField(max_length=300, blank=True)
    normalized_query = models.CharField(max_length=300, blank=True)
    filters = models.JSONField(default=dict)
    alert_opt_in = models.BooleanField(default=False)
    frequency = models.CharField(max_length=16, choices=Frequency.choices, default=Frequency.WEEKLY)
    cooldown_hours = models.PositiveSmallIntegerField(default=24)
    last_notified_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "name"), name="discovery_saved_search_name_unique"
            )
        ]
        ordering = ("-updated_at",)


class Wishlist(TimestampedModel):
    class Visibility(models.TextChoices):
        PRIVATE = "private", "Private"
        UNLISTED = "unlisted", "Unlisted"
        PUBLIC = "public", "Public"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="wishlists", on_delete=models.CASCADE
    )
    name = models.CharField(max_length=120)
    visibility = models.CharField(
        max_length=16, choices=Visibility.choices, default=Visibility.PRIVATE
    )
    share_token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("user", "name"), name="discovery_wishlist_name_unique")
        ]
        ordering = ("-updated_at",)


class WishlistItem(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    wishlist = models.ForeignKey(Wishlist, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name="wishlist_items", on_delete=models.CASCADE)
    sku = models.ForeignKey(
        SKU, null=True, blank=True, related_name="wishlist_items", on_delete=models.CASCADE
    )
    note = models.CharField(max_length=300, blank=True)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("wishlist", "product", "sku"), name="discovery_wishlist_item_unique"
            )
        ]
        ordering = ("-added_at",)


class FollowSubscription(TimestampedModel):
    class TargetType(models.TextChoices):
        BRAND = "brand", "Brand"
        CATEGORY = "category", "Category"
        PRODUCT = "product", "Product"
        COLLECTION = "collection", "Collection"

    class Channel(models.TextChoices):
        IN_APP = "in_app", "In app"
        EMAIL = "email", "Email"
        SMS = "sms", "SMS"
        PUSH = "push", "Push"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="follows", on_delete=models.CASCADE
    )
    target_type = models.CharField(max_length=16, choices=TargetType.choices)
    target_id = models.UUIDField()
    channel = models.CharField(max_length=16, choices=Channel.choices)
    frequency = models.CharField(max_length=16, default="weekly")
    active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "target_type", "target_id", "channel"),
                name="discovery_follow_unique",
            )
        ]


class RecentView(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="recent_product_views", on_delete=models.CASCADE
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    view_count = models.PositiveIntegerField(default=1)
    last_viewed_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("user", "product"), name="discovery_recent_view_unique")
        ]
        ordering = ("-last_viewed_at",)


class ComparisonSet(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="comparison_sets", on_delete=models.CASCADE
    )
    name = models.CharField(max_length=120)
    share_token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    public = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "name"), name="discovery_comparison_name_unique"
            )
        ]


class ComparisonItem(models.Model):
    comparison = models.ForeignKey(ComparisonSet, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    position = models.PositiveSmallIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("comparison", "product"), name="discovery_comparison_product_unique"
            ),
            models.UniqueConstraint(
                fields=("comparison", "position"), name="discovery_comparison_position_unique"
            ),
            models.CheckConstraint(
                condition=Q(position__gte=1) & Q(position__lte=4),
                name="discovery_comparison_position_range",
            ),
        ]
        ordering = ("position",)


class ContentEntry(TimestampedModel):
    class Kind(models.TextChoices):
        GUIDE = "guide", "Guide"
        FAQ = "faq", "FAQ"
        GLOSSARY = "glossary", "Glossary"
        COLLECTION = "collection", "Editorial collection"
        LANDING = "landing", "Landing page"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField(max_length=260)
    kind = models.CharField(max_length=20, choices=Kind.choices)
    locale = models.CharField(max_length=15, default="fa-IR")
    audience = models.CharField(max_length=40, default="public")
    status = models.CharField(max_length=20, default="draft")
    published_revision = models.ForeignKey(
        "ContentRevision",
        null=True,
        blank=True,
        related_name="published_entries",
        on_delete=models.PROTECT,
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="owned_content", on_delete=models.PROTECT
    )
    next_review_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("slug", "locale"), name="discovery_content_slug_locale_unique"
            )
        ]
        ordering = ("kind", "slug")


class ContentRevision(TimestampedModel):
    class State(models.TextChoices):
        DRAFT = "draft", "Draft"
        IN_REVIEW = "in_review", "In review"
        CHANGES_REQUESTED = "changes_requested", "Changes requested"
        APPROVED = "approved", "Approved"
        PUBLISHED = "published", "Published"
        SUPERSEDED = "superseded", "Superseded"
        SUSPENDED = "suspended", "Suspended"
        ARCHIVED = "archived", "Archived"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    entry = models.ForeignKey(ContentEntry, related_name="revisions", on_delete=models.CASCADE)
    revision_number = models.PositiveIntegerField()
    state = models.CharField(max_length=24, choices=State.choices, default=State.DRAFT)
    title = models.CharField(max_length=300)
    excerpt = models.CharField(max_length=500)
    body = models.JSONField(default=list)
    seo_title = models.CharField(max_length=70)
    seo_description = models.CharField(max_length=180)
    canonical_path = models.CharField(max_length=500)
    schema_type = models.CharField(max_length=50, default="Article")
    source_label = models.CharField(max_length=240)
    source_url = models.URLField(max_length=1000, blank=True)
    related_entities = models.JSONField(default=list)
    content_hash = models.CharField(max_length=64)
    change_summary = models.CharField(max_length=500)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="content_revisions", on_delete=models.PROTECT
    )
    submitted_at = models.DateTimeField(null=True, blank=True)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="content_reviews",
        on_delete=models.PROTECT,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    review_note = models.CharField(max_length=500, blank=True)
    published_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="content_publications",
        on_delete=models.PROTECT,
    )
    published_at = models.DateTimeField(null=True, blank=True)
    knowledge_eligible = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("entry", "revision_number"),
                name="discovery_content_revision_sequence_unique",
            )
        ]
        ordering = ("-created_at",)


class RedirectRule(TimestampedModel):
    from_path = models.CharField(max_length=500, unique=True)
    to_path = models.CharField(max_length=500)
    permanent = models.BooleanField(default=True)
    active = models.BooleanField(default=True)
    reason = models.CharField(max_length=300)


class SearchIndexRun(models.Model):
    class Status(models.TextChoices):
        RUNNING = "running", "Running"
        READY = "ready", "Ready"
        FAILED = "failed", "Failed"
        SUPERSEDED = "superseded", "Superseded"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    alias = models.CharField(max_length=120)
    index_name = models.CharField(max_length=180, unique=True)
    backend = models.CharField(max_length=24)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.RUNNING)
    document_count = models.PositiveIntegerField(default=0)
    source_count = models.PositiveIntegerField(default=0)
    checksum_sha256 = models.CharField(max_length=64, blank=True)
    mapping_version = models.PositiveIntegerField(default=1)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    initiated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    error = models.CharField(max_length=500, blank=True)

    class Meta:
        ordering = ("-started_at",)


class GoldenQuery(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.SlugField(max_length=120, unique=True)
    locale = models.CharField(max_length=15, default="fa-IR")
    query = models.CharField(max_length=300)
    expected = models.JSONField(default=list)
    max_rank = models.PositiveSmallIntegerField(default=5)
    family = models.CharField(max_length=120)
    source_label = models.CharField(max_length=240)
    enabled = models.BooleanField(default=True)
