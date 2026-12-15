from __future__ import annotations

from typing import Any

from rest_framework import serializers

from notifications.models import NotificationPreference

from ..models import Address, ConsentDocument, CustomerProfile, Identity, Session


class EmptySerializer(serializers.Serializer):  # type: ignore[misc]
    """Schema marker for endpoints whose response is assembled from policy-safe projections."""


class DeviceInputSerializer(serializers.Serializer):  # type: ignore[misc]
    fingerprint = serializers.CharField(max_length=200)
    name = serializers.CharField(max_length=120)
    platform = serializers.ChoiceField(choices=["web", "android", "ios", "windows", "unknown"])
    app_version = serializers.CharField(max_length=32, required=False, allow_blank=True)


class OtpRequestSerializer(serializers.Serializer):  # type: ignore[misc]
    identifier = serializers.CharField(max_length=254)
    purpose = serializers.ChoiceField(choices=["login", "recovery"], default="login")


class OtpVerifySerializer(serializers.Serializer):  # type: ignore[misc]
    challenge_id = serializers.UUIDField()
    code = serializers.RegexField(r"^\d{6}$")
    device = DeviceInputSerializer()
    client_type = serializers.ChoiceField(choices=["web", "mobile"], default="mobile")


class RefreshSerializer(serializers.Serializer):  # type: ignore[misc]
    refresh_token = serializers.CharField(required=False, allow_blank=True)
    client_type = serializers.ChoiceField(choices=["web", "mobile"], default="mobile")


class MfaEnrollSerializer(serializers.Serializer):  # type: ignore[misc]
    preauth_token = serializers.CharField()


class MfaVerifySerializer(serializers.Serializer):  # type: ignore[misc]
    preauth_token = serializers.CharField()
    method_id = serializers.UUIDField(required=False)
    code = serializers.RegexField(r"^(?:\d{6}|[0-9a-fA-F]{10})$")
    client_type = serializers.ChoiceField(choices=["web", "mobile"], default="mobile")


class IdentityLinkRequestSerializer(serializers.Serializer):  # type: ignore[misc]
    identifier = serializers.CharField(max_length=254)


class IdentityLinkVerifySerializer(serializers.Serializer):  # type: ignore[misc]
    challenge_id = serializers.UUIDField()
    code = serializers.RegexField(r"^\d{6}$")


class AccountMergeRequestSerializer(serializers.Serializer):  # type: ignore[misc]
    identifier = serializers.CharField(max_length=254)


class AccountMergeVerifySerializer(serializers.Serializer):  # type: ignore[misc]
    merge_id = serializers.UUIDField()
    challenge_id = serializers.UUIDField()
    code = serializers.RegexField(r"^\d{6}$")


class RoleAssignmentSerializer(serializers.Serializer):  # type: ignore[misc]
    user_id = serializers.UUIDField()
    role_code = serializers.CharField(max_length=80)
    scope_type = serializers.CharField(max_length=40, default="global")
    scope_id = serializers.CharField(max_length=80, default="*")
    valid_to = serializers.DateTimeField(required=False, allow_null=True)
    reason = serializers.CharField(max_length=240)


class ConsoleUserUpdateSerializer(serializers.Serializer):  # type: ignore[misc]
    status = serializers.ChoiceField(choices=("active", "suspended", "deleted"))
    revoke_sessions = serializers.BooleanField(default=True)
    reason = serializers.CharField(min_length=5, max_length=300)


class ProfileSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = CustomerProfile
        fields = (
            "display_name",
            "locale",
            "timezone",
            "display_currency",
            "calendar",
            "accessibility_preferences",
            "personalization_enabled",
            "updated_at",
        )
        read_only_fields = ("updated_at",)


class AddressSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    recipient = serializers.CharField(write_only=True)
    phone = serializers.CharField(write_only=True)
    line = serializers.CharField(write_only=True)
    postal_code = serializers.CharField(write_only=True, required=False, allow_blank=True)
    plate = serializers.CharField(write_only=True, required=False, allow_blank=True)
    unit = serializers.CharField(write_only=True, required=False, allow_blank=True)
    private = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Address
        fields = (
            "id",
            "label",
            "recipient",
            "phone",
            "line",
            "postal_code",
            "plate",
            "unit",
            "private",
            "country_code",
            "region_code",
            "city",
            "district",
            "latitude",
            "longitude",
            "is_default",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")

    def get_private(self, obj: Address) -> dict[str, str]:
        return obj.private_fields()

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        attrs = super().validate(attrs)
        translation = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
        postal_code = str(attrs.get("postal_code", "")).translate(translation).replace("-", "")
        country_code = str(attrs.get("country_code", getattr(self.instance, "country_code", "")))
        if country_code.upper() == "IR" and (len(postal_code) != 10 or not postal_code.isdigit()):
            raise serializers.ValidationError(
                {"postal_code": "کدپستی ایران باید دقیقاً ده رقم باشد."}
            )
        if postal_code:
            attrs["postal_code"] = postal_code
        attrs["country_code"] = country_code.upper()
        return attrs

    def create(self, validated_data: dict[str, Any]) -> Address:
        private = {
            key: validated_data.pop(key, "")
            for key in ("recipient", "phone", "line", "postal_code", "plate", "unit")
        }
        address = Address(**validated_data)
        address.set_private_fields(**private)
        address.save()
        return address

    def update(self, instance: Address, validated_data: dict[str, Any]) -> Address:
        current = instance.private_fields()
        private = {
            key: validated_data.pop(key, current[key])
            for key in ("recipient", "phone", "line", "postal_code", "plate", "unit")
        }
        for key, value in validated_data.items():
            setattr(instance, key, value)
        instance.set_private_fields(**private)
        instance.save()
        return instance


class ConsentDocumentSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = ConsentDocument
        fields = (
            "id",
            "purpose",
            "version",
            "locale",
            "title",
            "content_url",
            "content_hash",
            "required",
            "effective_at",
        )


class ConsentActionSerializer(serializers.Serializer):  # type: ignore[misc]
    document_id = serializers.IntegerField()


class BeautyProfileSerializer(serializers.Serializer):  # type: ignore[misc]
    consent_id = serializers.UUIDField()
    self_reported_data = serializers.DictField()

    def validate_self_reported_data(self, value: dict[str, Any]) -> dict[str, Any]:
        allowed = {
            "skin_type",
            "hair_type",
            "concerns",
            "sensitivities",
            "pregnancy_lactation",
            "preferences",
            "budget",
            "goals",
        }
        unknown = set(value) - allowed
        if unknown:
            raise serializers.ValidationError(f"Unsupported fields: {', '.join(sorted(unknown))}")
        return value


class NotificationPreferenceSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = NotificationPreference
        fields = ("id", "purpose", "channel", "enabled", "quiet_hours", "updated_at")
        read_only_fields = ("id", "updated_at")


def identity_payload(identity: Identity) -> dict[str, Any]:
    return {
        "id": str(identity.id),
        "kind": identity.kind,
        "masked_value": identity.masked_value,
        "verified_at": identity.verified_at,
        "is_primary": identity.is_primary,
    }


def session_payload(session: Session, *, current_id: object) -> dict[str, Any]:
    return {
        "id": str(session.id),
        "current": str(session.id) == str(current_id),
        "device": {
            "id": str(session.device_id),
            "name": session.device.name,
            "platform": session.device.platform,
            "app_version": session.device.app_version,
        },
        "mfa_verified_at": session.mfa_verified_at,
        "last_seen_at": session.last_seen_at,
        "created_at": session.created_at,
        "revoked_at": session.revoked_at,
    }
