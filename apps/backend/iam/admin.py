from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):  # type: ignore[type-arg]
    ordering = ("-date_joined",)
    list_display = ("email", "phone_e164", "status", "is_staff", "is_active")
    list_filter = ("status", "is_staff", "is_active")
    search_fields = ("email", "phone_e164")
    fieldsets = (
        (None, {"fields": ("email", "phone_e164", "password")}),
        ("Profile", {"fields": ("locale", "timezone", "status")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups")}),
        ("Important dates", {"fields": ("last_login", "date_joined", "updated_at")}),
    )
    readonly_fields = ("date_joined", "updated_at", "last_login")
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("email", "phone_e164", "password1", "password2", "is_staff"),
            },
        ),
    )
