import uuid
from datetime import datetime, timedelta
from typing import ClassVar

from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from django.db.models import Q
from django.utils import timezone

from core.crypto import decrypt_text, encrypt_text, stable_hash

from .managers import UserManager


class User(AbstractBaseUser, PermissionsMixin):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        SUSPENDED = "suspended", "Suspended"
        DELETED = "deleted", "Deleted"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True, blank=True, null=True)
    phone_e164 = models.CharField(max_length=18, unique=True, blank=True, null=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)
    locale = models.CharField(max_length=10, default="fa-IR")
    timezone = models.CharField(max_length=64, default="Asia/Tehran")
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager()

    USERNAME_FIELD: ClassVar[str] = "email"
    REQUIRED_FIELDS: ClassVar[list[str]] = []

    class Meta:
        ordering = ("-date_joined",)
        constraints = [
            models.CheckConstraint(
                condition=Q(email__isnull=False) | Q(phone_e164__isnull=False),
                name="iam_user_has_identity",
            )
        ]

    def __str__(self) -> str:
        identity = self.identities.filter(is_primary=True).first()
        return identity.masked_value if identity else str(self.pk)


class Identity(models.Model):
    class Kind(models.TextChoices):
        EMAIL = "email", "Email"
        PHONE = "phone", "Phone"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, related_name="identities", on_delete=models.CASCADE)
    kind = models.CharField(max_length=12, choices=Kind.choices)
    value_hash = models.CharField(max_length=64)
    value_encrypted = models.TextField()
    masked_value = models.CharField(max_length=254)
    verified_at = models.DateTimeField(null=True, blank=True)
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("kind", "value_hash"), name="iam_identity_unique"),
            models.UniqueConstraint(
                fields=("user", "kind"),
                condition=Q(is_primary=True),
                name="iam_identity_one_primary_per_kind",
            ),
        ]

    @staticmethod
    def normalize(kind: str, value: str) -> str:
        normalized = value.strip().lower() if kind == Identity.Kind.EMAIL else value.strip()
        return normalized

    @classmethod
    def lookup_hash(cls, kind: str, value: str) -> str:
        return stable_hash(cls.normalize(kind, value), purpose=f"identity:{kind}")

    @classmethod
    def create_verified(cls, *, user: User, kind: str, value: str, primary: bool) -> "Identity":
        normalized = cls.normalize(kind, value)
        masked = mask_identity(kind, normalized)
        identity, _ = cls.objects.update_or_create(
            kind=kind,
            value_hash=cls.lookup_hash(kind, normalized),
            defaults={
                "user": user,
                "value_encrypted": encrypt_text(normalized),
                "masked_value": masked,
                "verified_at": timezone.now(),
                "is_primary": primary,
            },
        )
        return identity

    def reveal(self) -> str:
        return decrypt_text(self.value_encrypted)


def mask_identity(kind: str, value: str) -> str:
    if kind == Identity.Kind.EMAIL:
        local, _, domain = value.partition("@")
        return f"{local[:2]}***@{domain}" if domain else "***"
    return f"***{value[-4:]}" if len(value) >= 4 else "***"


class OtpChallenge(models.Model):
    class Purpose(models.TextChoices):
        LOGIN = "login", "Login"
        LINK_IDENTITY = "link_identity", "Link identity"
        RECOVERY = "recovery", "Recovery"
        ACCOUNT_MERGE = "account_merge", "Account merge"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        VERIFIED = "verified", "Verified"
        LOCKED = "locked", "Locked"
        EXPIRED = "expired", "Expired"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    purpose = models.CharField(max_length=24, choices=Purpose.choices)
    kind = models.CharField(max_length=12, choices=Identity.Kind.choices)
    target_hash = models.CharField(max_length=64, db_index=True)
    target_encrypted = models.TextField()
    code_hash = models.CharField(max_length=256)
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    attempts = models.PositiveSmallIntegerField(default=0)
    max_attempts = models.PositiveSmallIntegerField(default=5)
    expires_at = models.DateTimeField()
    verified_at = models.DateTimeField(null=True, blank=True)
    requested_ip_hash = models.CharField(max_length=64, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    @property
    def active(self) -> bool:
        return self.status == self.Status.PENDING and self.expires_at > timezone.now()


class Device(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, related_name="devices", on_delete=models.CASCADE)
    fingerprint_hash = models.CharField(max_length=64)
    name = models.CharField(max_length=120)
    platform = models.CharField(max_length=24)
    app_version = models.CharField(max_length=32, blank=True)
    trusted_at = models.DateTimeField(null=True, blank=True)
    last_seen_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("user", "fingerprint_hash"), name="iam_device_unique")
        ]


class Session(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, related_name="sessions", on_delete=models.CASCADE)
    device = models.ForeignKey(Device, related_name="sessions", on_delete=models.CASCADE)
    access_token_hash = models.CharField(max_length=64, unique=True)
    refresh_family = models.UUIDField(default=uuid.uuid4, db_index=True)
    access_expires_at = models.DateTimeField()
    refresh_expires_at = models.DateTimeField()
    mfa_verified_at = models.DateTimeField(null=True, blank=True)
    last_seen_at = models.DateTimeField(auto_now=True)
    ip_hash = models.CharField(max_length=64, blank=True)
    user_agent = models.CharField(max_length=300, blank=True)
    revoked_at = models.DateTimeField(null=True, blank=True)
    revoke_reason = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_active(self) -> bool:
        return self.revoked_at is None and self.access_expires_at > timezone.now()


class RefreshToken(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    session = models.ForeignKey(Session, related_name="refresh_tokens", on_delete=models.CASCADE)
    token_hash = models.CharField(max_length=64, unique=True)
    expires_at = models.DateTimeField()
    used_at = models.DateTimeField(null=True, blank=True)
    revoked_at = models.DateTimeField(null=True, blank=True)
    replaced_by = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)


class PreAuthChallenge(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    token_hash = models.CharField(max_length=64, unique=True)
    device_payload = models.JSONField(default=dict)
    ip_hash = models.CharField(max_length=64, blank=True)
    expires_at = models.DateTimeField()
    attempts = models.PositiveSmallIntegerField(default=0)
    consumed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class MfaMethod(models.Model):
    class Kind(models.TextChoices):
        TOTP = "totp", "Authenticator app"
        RECOVERY = "recovery", "Recovery code"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, related_name="mfa_methods", on_delete=models.CASCADE)
    kind = models.CharField(max_length=16, choices=Kind.choices, default=Kind.TOTP)
    label = models.CharField(max_length=80, default="Authenticator")
    secret_encrypted = models.TextField()
    confirmed_at = models.DateTimeField(null=True, blank=True)
    last_used_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_confirmed(self) -> bool:
        return self.confirmed_at is not None

    def reveal_secret(self) -> str:
        return decrypt_text(self.secret_encrypted)


class RecoveryCode(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    method = models.ForeignKey(MfaMethod, related_name="recovery_codes", on_delete=models.CASCADE)
    code_hash = models.CharField(max_length=256)
    used_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class Permission(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=120, unique=True)
    resource = models.CharField(max_length=80)
    action = models.CharField(max_length=60)
    description = models.CharField(max_length=240, blank=True)


class Role(models.Model):
    class Risk(models.TextChoices):
        LOW = "low", "Low"
        MEDIUM = "medium", "Medium"
        HIGH = "high", "High"
        CRITICAL = "critical", "Critical"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=80, unique=True)
    name = models.CharField(max_length=120)
    risk_level = models.CharField(max_length=16, choices=Risk.choices, default=Risk.LOW)
    requires_mfa = models.BooleanField(default=False)
    permissions = models.ManyToManyField(Permission, through="RolePermission", related_name="roles")


class RolePermission(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("role", "permission"), name="iam_role_permission_unique"
            )
        ]


class RoleAssignment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, related_name="role_assignments", on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.PROTECT)
    scope_type = models.CharField(max_length=40, default="global")
    scope_id = models.CharField(max_length=80, default="*")
    valid_from = models.DateTimeField(default=timezone.now)
    valid_to = models.DateTimeField(null=True, blank=True)
    suspended_at = models.DateTimeField(null=True, blank=True)
    granted_by = models.ForeignKey(
        User, null=True, blank=True, related_name="granted_roles", on_delete=models.SET_NULL
    )
    reason = models.CharField(max_length=240)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "role", "scope_type", "scope_id"), name="iam_role_assignment_unique"
            )
        ]

    @property
    def active(self) -> bool:
        now = timezone.now()
        return (
            self.suspended_at is None
            and self.valid_from <= now
            and (self.valid_to is None or self.valid_to > now)
        )


class AccessReview(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    assignment = models.ForeignKey(RoleAssignment, on_delete=models.CASCADE)
    reviewer = models.ForeignKey(User, related_name="access_reviews", on_delete=models.PROTECT)
    due_at = models.DateTimeField()
    status = models.CharField(max_length=24, default="pending")
    decision_reason = models.CharField(max_length=240, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)


class ConsentDocument(models.Model):
    purpose = models.CharField(max_length=80)
    version = models.CharField(max_length=32)
    locale = models.CharField(max_length=10, default="fa-IR")
    title = models.CharField(max_length=160)
    content_url = models.URLField()
    content_hash = models.CharField(max_length=64)
    required = models.BooleanField(default=False)
    effective_at = models.DateTimeField(default=timezone.now)
    retired_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("purpose", "version", "locale"), name="iam_consent_document_unique"
            )
        ]


class Consent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, related_name="consents", on_delete=models.CASCADE)
    document = models.ForeignKey(ConsentDocument, on_delete=models.PROTECT)
    granted_at = models.DateTimeField(default=timezone.now)
    withdrawn_at = models.DateTimeField(null=True, blank=True)
    source = models.CharField(max_length=32, default="user")
    evidence = models.JSONField(default=dict)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("user", "document"), name="iam_consent_unique")
        ]

    @property
    def active(self) -> bool:
        return self.withdrawn_at is None


class CustomerProfile(models.Model):
    user = models.OneToOneField(
        User, primary_key=True, related_name="customer_profile", on_delete=models.CASCADE
    )
    display_name = models.CharField(max_length=120, blank=True)
    locale = models.CharField(max_length=10, default="fa-IR")
    timezone = models.CharField(max_length=64, default="Asia/Tehran")
    display_currency = models.CharField(max_length=3, default="IRR")
    calendar = models.CharField(max_length=16, default="gregorian")
    accessibility_preferences = models.JSONField(default=dict)
    personalization_enabled = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)


class BeautyProfile(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, related_name="beauty_profile", on_delete=models.CASCADE)
    consent = models.ForeignKey(Consent, on_delete=models.PROTECT)
    self_reported_data = models.JSONField(default=dict)
    updated_at = models.DateTimeField(auto_now=True)


class Address(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, related_name="addresses", on_delete=models.CASCADE)
    label = models.CharField(max_length=80)
    recipient_encrypted = models.TextField()
    phone_encrypted = models.TextField()
    line_encrypted = models.TextField()
    postal_code_encrypted = models.TextField(blank=True)
    country_code = models.CharField(max_length=2)
    region_code = models.CharField(max_length=80, blank=True)
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100, blank=True)
    plate_encrypted = models.TextField(blank=True)
    unit_encrypted = models.TextField(blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    is_default = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user",), condition=Q(is_default=True), name="iam_address_one_default"
            )
        ]

    def set_private_fields(
        self,
        *,
        recipient: str,
        phone: str,
        line: str,
        postal_code: str,
        plate: str = "",
        unit: str = "",
    ) -> None:
        self.recipient_encrypted = encrypt_text(recipient)
        self.phone_encrypted = encrypt_text(phone)
        self.line_encrypted = encrypt_text(line)
        self.postal_code_encrypted = encrypt_text(postal_code) if postal_code else ""
        self.plate_encrypted = encrypt_text(plate) if plate else ""
        self.unit_encrypted = encrypt_text(unit) if unit else ""

    def private_fields(self) -> dict[str, str]:
        return {
            "recipient": decrypt_text(self.recipient_encrypted),
            "phone": decrypt_text(self.phone_encrypted),
            "line": decrypt_text(self.line_encrypted),
            "postal_code": decrypt_text(self.postal_code_encrypted)
            if self.postal_code_encrypted
            else "",
            "plate": decrypt_text(self.plate_encrypted) if self.plate_encrypted else "",
            "unit": decrypt_text(self.unit_encrypted) if self.unit_encrypted else "",
        }


class PrivacyRequest(models.Model):
    class Kind(models.TextChoices):
        EXPORT = "export", "Export"
        DELETE = "delete", "Delete"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, related_name="privacy_requests", on_delete=models.CASCADE)
    kind = models.CharField(max_length=16, choices=Kind.choices)
    status = models.CharField(max_length=24, default="pending")
    result = models.JSONField(null=True, blank=True)
    execute_after = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @classmethod
    def deletion_deadline(cls) -> datetime:
        return timezone.now() + timedelta(days=7)


class AccountMergeRequest(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    source_user = models.ForeignKey(User, related_name="merge_sources", on_delete=models.CASCADE)
    target_user = models.ForeignKey(User, related_name="merge_targets", on_delete=models.CASCADE)
    proof_challenge = models.OneToOneField(OtpChallenge, on_delete=models.PROTECT)
    status = models.CharField(max_length=24, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
