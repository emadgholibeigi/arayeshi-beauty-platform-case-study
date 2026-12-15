from django.contrib import admin

from .models import (
    CareReminder,
    ExperienceLog,
    FeedbackCase,
    ModerationDecision,
    ProductAnswer,
    ProductQuestion,
    RecallAcknowledgement,
    ResearchSession,
    ResearchStudy,
    Review,
    ReviewAppeal,
    ReviewReport,
    ReviewResponse,
    VisualCalibration,
    VisualSession,
)


class ImmutableEvidenceAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    def has_delete_permission(self, request, obj=None):  # type: ignore[no-untyped-def]
        return False

    def has_change_permission(self, request, obj=None):  # type: ignore[no-untyped-def]
        return obj is None


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = ("id", "product", "rating", "verified_purchase", "status", "created_at")
    list_filter = ("status", "verified_purchase", "rating")
    search_fields = ("body", "product__canonical_name")
    readonly_fields = ("verified_purchase", "helpful_count", "published_at")


@admin.register(ModerationDecision)
class ModerationDecisionAdmin(ImmutableEvidenceAdmin):
    list_display = ("review", "action", "automated", "actor", "created_at")
    list_filter = ("action", "automated", "policy_version")


@admin.register(FeedbackCase)
class FeedbackCaseAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = ("public_number", "source", "category", "severity", "frequency", "status")
    list_filter = ("source", "severity", "status")
    search_fields = ("public_number", "body_redacted", "category")
    readonly_fields = ("body_encrypted", "normalized_key", "frequency")


@admin.register(VisualSession)
class VisualSessionAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = ("id", "mode", "processing_mode", "raw_asset_retained", "status", "expires_at")
    list_filter = ("mode", "processing_mode", "status", "raw_asset_retained")
    readonly_fields = ("consent_id", "deleted_at")


admin.site.register(ReviewAppeal)
admin.site.register(ReviewReport)
admin.site.register(ReviewResponse)
admin.site.register(ProductQuestion)
admin.site.register(ProductAnswer)
admin.site.register(VisualCalibration)
admin.site.register(CareReminder)
admin.site.register(ExperienceLog)
admin.site.register(RecallAcknowledgement)
admin.site.register(ResearchStudy)
admin.site.register(ResearchSession)
