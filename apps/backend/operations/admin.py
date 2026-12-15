from django.contrib import admin

from .models import (
    AIConversation,
    AIEvaluationCase,
    AIEvaluationRun,
    AIMessage,
    AIPolicy,
    AnalyticsEvent,
    Carrier,
    ConfigurationRevision,
    CoverageCertification,
    CustomerJourney,
    CustomerSegment,
    DataRetentionPolicy,
    Experiment,
    ExpertAvailability,
    FeatureFlag,
    FinancialAccount,
    FinancialJournal,
    FinancialJournalLine,
    FulfillmentPackage,
    GiftValueAccount,
    GiftValueEntry,
    GoLiveDecision,
    GovernedExport,
    ImpersonationSession,
    Incident,
    JourneyEnrollment,
    KnowledgeArticle,
    KPIDefinition,
    KPISnapshot,
    LegalHold,
    LoyaltyAccount,
    LoyaltyEntry,
    MarketingPreference,
    OperationalDrill,
    PaymentDispute,
    PlatformParity,
    PurgeExecution,
    Refund,
    ReleaseReadiness,
    RequirementEvidence,
    ReturnCase,
    ReturnDispute,
    ReturnPolicy,
    RiskAppeal,
    RiskCase,
    RiskRule,
    SellerStatement,
    Settlement,
    Shipment,
    ShipmentEvent,
    SourcingRequest,
    Supplier,
    SupportSLA,
    SupportTicket,
    SupportTicketEvent,
    UATExecution,
    WalletAccount,
    WalletEntry,
)


class ReadOnlyAuditAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    def has_add_permission(self, request: object) -> bool:
        return False

    def has_change_permission(self, request: object, obj: object | None = None) -> bool:
        return False

    def has_delete_permission(self, request: object, obj: object | None = None) -> bool:
        return False


@admin.register(FulfillmentPackage)
class FulfillmentPackageAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = ("public_number", "seller_order", "status", "weight_grams", "updated_at")
    list_filter = ("status",)
    search_fields = ("public_number", "seller_order__public_number")
    readonly_fields = ("packing_slip_hash", "accepted_at", "packed_at", "handed_off_at")


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = ("tracking_code", "carrier", "status", "latest_occurred_at", "delivered_at")
    list_filter = ("carrier", "status")
    search_fields = ("tracking_code", "package__public_number")
    readonly_fields = ("proof_encrypted",)


@admin.register(ReturnCase)
class ReturnCaseAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = ("public_number", "order", "status", "reason_code", "due_at", "assigned_to")
    list_filter = ("status", "reason_code", "policy")
    search_fields = ("public_number", "order__public_number", "user__email")
    readonly_fields = ("description_encrypted", "eligibility", "evidence")


@admin.register(Refund)
class RefundAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = ("public_reference", "amount_minor", "currency", "status", "completed_at")
    list_filter = ("status", "currency", "requires_second_approval")
    search_fields = ("public_reference", "return_case__public_number")
    readonly_fields = ("receipt_hash", "provider_reference", "idempotency_key")


@admin.register(Settlement)
class SettlementAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = ("public_reference", "statement", "amount_minor", "status", "paid_at")
    list_filter = ("status", "currency")
    search_fields = ("public_reference", "statement__public_number")
    readonly_fields = ("bank_reference", "paid_at")


@admin.register(SourcingRequest)
class SourcingRequestAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = ("public_number", "request_type", "name", "brand_name", "status", "due_at")
    list_filter = ("request_type", "status", "market", "visibility")
    search_fields = ("public_number", "name", "latin_name", "brand_name", "barcode")
    readonly_fields = ("normalized_key", "details", "vote_count", "priority_score")


@admin.register(SupportTicket)
class SupportTicketAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = (
        "public_number",
        "category",
        "severity",
        "status",
        "assigned_to",
        "first_response_due_at",
    )
    list_filter = ("category", "severity", "status", "channel")
    search_fields = ("public_number", "subject", "user__email", "order__public_number")


@admin.register(KnowledgeArticle)
class KnowledgeArticleAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = ("slug", "locale", "version", "status", "owner", "reviewer", "review_due_at")
    list_filter = ("status", "audience", "locale")
    search_fields = ("slug", "title", "body")


@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    list_display = ("public_number", "severity", "title", "status", "commander", "started_at")
    list_filter = ("severity", "status")
    search_fields = ("public_number", "title")


for audit_model in (
    FinancialJournal,
    FinancialJournalLine,
    ShipmentEvent,
    AnalyticsEvent,
    LoyaltyEntry,
    ConfigurationRevision,
    RequirementEvidence,
    UATExecution,
    PlatformParity,
    OperationalDrill,
    CoverageCertification,
    GoLiveDecision,
    KPISnapshot,
    AIMessage,
    AIEvaluationRun,
    SupportTicketEvent,
    WalletEntry,
    GiftValueEntry,
    GovernedExport,
    ImpersonationSession,
    PurgeExecution,
):
    admin.site.register(audit_model, ReadOnlyAuditAdmin)


for config_model in (
    Carrier,
    ReturnPolicy,
    FinancialAccount,
    SellerStatement,
    Supplier,
    SupportSLA,
    AIPolicy,
    AIEvaluationCase,
    AIConversation,
    KPIDefinition,
    LoyaltyAccount,
    RiskRule,
    RiskCase,
    FeatureFlag,
    ReleaseReadiness,
    ReturnDispute,
    PaymentDispute,
    WalletAccount,
    ExpertAvailability,
    MarketingPreference,
    CustomerSegment,
    CustomerJourney,
    JourneyEnrollment,
    Experiment,
    DataRetentionPolicy,
    LegalHold,
    GiftValueAccount,
    RiskAppeal,
):
    admin.site.register(config_model)
