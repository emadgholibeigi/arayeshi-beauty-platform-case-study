from django.contrib import admin

from .models import (
    BundleDefinition,
    Cart,
    CheckoutSession,
    GiftReceipt,
    GiftWrapOption,
    InventoryReservation,
    Invoice,
    Order,
    PaymentIntent,
    PickupPoint,
    PreorderCampaign,
    Promotion,
    ReconciliationRun,
    SampleRule,
    SellerOrder,
    ShippingRate,
    ShippingService,
    ShippingZone,
    WebhookInbox,
)


class NoDeleteAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    def has_delete_permission(self, request: object, obj: object | None = None) -> bool:
        return False


@admin.register(Cart)
class CartAdmin(NoDeleteAdmin):
    list_display = ("id", "user", "currency", "status", "version", "expires_at")
    list_filter = ("status", "currency")
    search_fields = ("id",)


@admin.register(CheckoutSession)
class CheckoutAdmin(NoDeleteAdmin):
    list_display = ("id", "status", "currency", "total_minor", "expires_at", "created_at")
    list_filter = ("status", "currency", "calculation_version")
    search_fields = ("id", "cart__id")
    exclude = ("address_encrypted",)


@admin.register(PaymentIntent)
class PaymentAdmin(NoDeleteAdmin):
    list_display = (
        "public_reference",
        "provider",
        "status",
        "amount_minor",
        "currency",
        "created_at",
    )
    list_filter = ("provider", "status", "currency")
    search_fields = ("public_reference", "id", "order__public_number")


@admin.register(Order)
class OrderAdmin(NoDeleteAdmin):
    list_display = ("public_number", "status", "total_minor", "currency", "placed_at")
    list_filter = ("status", "currency")
    search_fields = ("public_number", "id")
    exclude = ("address_snapshot_encrypted",)


@admin.register(SellerOrder)
class SellerOrderAdmin(NoDeleteAdmin):
    list_display = ("public_number", "seller", "status", "total_minor", "dispatch_due_at")
    list_filter = ("status", "currency")
    search_fields = ("public_number", "order__public_number", "seller__display_name")


@admin.register(Promotion)
class PromotionAdmin(NoDeleteAdmin):
    list_display = ("code", "scope", "funding", "status", "consumed_budget_minor")
    list_filter = ("scope", "funding", "status", "currency")
    search_fields = ("code", "name")
    readonly_fields = ("consumed_budget_minor",)


@admin.register(WebhookInbox)
class WebhookInboxAdmin(NoDeleteAdmin):
    list_display = (
        "external_event_id",
        "provider",
        "signature_status",
        "status",
        "received_at",
    )
    list_filter = ("provider", "signature_status", "status")
    search_fields = ("external_event_id", "payload_checksum")
    readonly_fields = (
        "provider",
        "external_event_id",
        "signature_status",
        "payload_checksum",
        "payload_redacted",
        "status",
        "received_at",
        "processed_at",
        "error_code",
    )


admin.site.register(ShippingZone, NoDeleteAdmin)
admin.site.register(ShippingService, NoDeleteAdmin)
admin.site.register(ShippingRate, NoDeleteAdmin)
admin.site.register(PickupPoint, NoDeleteAdmin)
admin.site.register(BundleDefinition, NoDeleteAdmin)
admin.site.register(SampleRule, NoDeleteAdmin)
admin.site.register(GiftWrapOption, NoDeleteAdmin)
admin.site.register(PreorderCampaign, NoDeleteAdmin)
admin.site.register(InventoryReservation, NoDeleteAdmin)
admin.site.register(Invoice, NoDeleteAdmin)
admin.site.register(GiftReceipt, NoDeleteAdmin)
admin.site.register(ReconciliationRun, NoDeleteAdmin)
