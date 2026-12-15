from __future__ import annotations

import json
import secrets
import uuid
from dataclasses import dataclass
from datetime import timedelta
from typing import Any

import phonenumbers
import pyotp
from django.conf import settings
from django.contrib.auth.hashers import check_password, make_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.exceptions import ValidationError as ApiValidationError

from core.crypto import decrypt_text, encrypt_text, stable_hash
from core.models import SecurityEvent
from core.services import audit, enqueue_event
from notifications.models import NotificationPreference

from .models import (
    AccountMergeRequest,
    Address,
    BeautyProfile,
    Consent,
    CustomerProfile,
    Device,
    Identity,
    MfaMethod,
    OtpChallenge,
    PreAuthChallenge,
    RecoveryCode,
    RefreshToken,
    Role,
    RoleAssignment,
    Session,
    User,
)
from .policies import user_requires_mfa


@dataclass(frozen=True)
class TokenPair:
    access_token: str
    refresh_token: str
    session: Session


def normalize_identifier(identifier: str) -> tuple[str, str]:
    raw = identifier.strip()
    if "@" in raw:
        value = raw.lower()
        try:
            validate_email(value)
        except ValidationError as exc:
            raise ValueError("Invalid identity") from exc
        return Identity.Kind.EMAIL, value
    try:
        parsed = phonenumbers.parse(raw, None)
    except phonenumbers.NumberParseException as exc:
        raise ValueError("Invalid identity") from exc
    if not phonenumbers.is_valid_number(parsed):
        raise ValueError("Invalid identity")
    return Identity.Kind.PHONE, phonenumbers.format_number(
        parsed, phonenumbers.PhoneNumberFormat.E164
    )


def request_otp(
    *, identifier: str, purpose: str, request: Any, user: User | None = None
) -> tuple[uuid.UUID, int]:
    ttl = settings.OTP_TTL_SECONDS
    try:
        kind, normalized = normalize_identifier(identifier)
    except ValueError:
        SecurityEvent.objects.create(event_type="otp.invalid_target", severity="info")
        return uuid.uuid4(), ttl
    target_hash = Identity.lookup_hash(kind, normalized)
    existing = OtpChallenge.objects.filter(
        target_hash=target_hash,
        purpose=purpose,
        status=OtpChallenge.Status.PENDING,
        created_at__gt=timezone.now() - timedelta(seconds=45),
    ).first()
    if existing:
        return existing.id, max(1, int((existing.expires_at - timezone.now()).total_seconds()))
    code = settings.OTP_SANDBOX_CODE if settings.DEBUG else f"{secrets.randbelow(1_000_000):06d}"
    ip = request.META.get("REMOTE_ADDR", "") if request else ""
    challenge = OtpChallenge.objects.create(
        purpose=purpose,
        kind=kind,
        target_hash=target_hash,
        target_encrypted=encrypt_text(normalized),
        code_hash=make_password(code),
        user=user,
        expires_at=timezone.now() + timedelta(seconds=ttl),
        max_attempts=settings.OTP_MAX_ATTEMPTS,
        requested_ip_hash=stable_hash(ip, purpose="ip") if ip else "",
    )
    enqueue_event(
        event_type="identity.otp_requested",
        aggregate_type="otp_challenge",
        aggregate_id=str(challenge.id),
        deduplication_key=f"otp-requested:{challenge.id}",
        payload={
            "challenge_id": str(challenge.id),
            "kind": kind,
            "delivery_envelope": encrypt_text(
                json.dumps({"destination": normalized, "code": code})
            ),
        },
        correlation_id=getattr(request, "correlation_id", ""),
    )
    return challenge.id, ttl


def verify_otp(*, challenge_id: str, code: str, request: Any) -> tuple[User, OtpChallenge]:
    failed = False
    result: tuple[User, OtpChallenge] | None = None
    with transaction.atomic():
        challenge = OtpChallenge.objects.select_for_update().filter(pk=challenge_id).first()
        if not challenge or not challenge.active:
            raise AuthenticationFailed("Code is invalid or expired", code="otp_invalid")
        challenge.attempts += 1
        if not check_password(code, challenge.code_hash):
            if challenge.attempts >= challenge.max_attempts:
                challenge.status = OtpChallenge.Status.LOCKED
            challenge.save(update_fields=("attempts", "status"))
            SecurityEvent.objects.create(
                event_type="otp.verification_failed",
                severity="warning",
                identity_hash=challenge.target_hash,
                details={"challenge_id": str(challenge.id), "attempts": challenge.attempts},
            )
            failed = True
        else:
            normalized = decrypt_text(challenge.target_encrypted)
            identity = (
                Identity.objects.select_related("user")
                .filter(
                    kind=challenge.kind,
                    value_hash=challenge.target_hash,
                )
                .first()
            )
            if challenge.purpose == OtpChallenge.Purpose.LINK_IDENTITY:
                if challenge.user is None:
                    raise AuthenticationFailed("Challenge context is invalid", code="otp_invalid")
                if identity and identity.user_id != challenge.user_id:
                    raise ApiValidationError(
                        {"identifier": "Identity belongs to another account"},
                        code="identity_conflict",
                    )
                user = challenge.user
                Identity.create_verified(
                    user=user,
                    kind=challenge.kind,
                    value=normalized,
                    primary=False,
                )
            elif identity:
                user = identity.user
            else:
                kwargs = (
                    {"email": normalized}
                    if challenge.kind == Identity.Kind.EMAIL
                    else {"phone_e164": normalized}
                )
                user = User.objects.create_user(**kwargs)
            customer_role = Role.objects.filter(code="customer").first()
            if customer_role:
                RoleAssignment.objects.get_or_create(
                    user=user,
                    role=customer_role,
                    scope_type="global",
                    scope_id="*",
                    defaults={"reason": "automatic_customer_onboarding"},
                )
            challenge.status = OtpChallenge.Status.VERIFIED
            challenge.verified_at = timezone.now()
            challenge.user = user
            challenge.save(update_fields=("status", "verified_at", "user", "attempts"))
            audit(
                actor=user,
                action="identity.otp_verified",
                resource_type="otp_challenge",
                resource_id=str(challenge.id),
                request=request,
            )
            result = (user, challenge)
    if failed or result is None:
        raise AuthenticationFailed("Code is invalid or expired", code="otp_invalid")
    return result


def _device_for(user: User, payload: dict[str, Any]) -> Device:
    fingerprint = str(payload.get("fingerprint", "unknown"))[:200]
    fingerprint_hash = stable_hash(fingerprint, purpose="device")
    device, _ = Device.objects.update_or_create(
        user=user,
        fingerprint_hash=fingerprint_hash,
        defaults={
            "name": str(payload.get("name", "Unknown device"))[:120],
            "platform": str(payload.get("platform", "unknown"))[:24],
            "app_version": str(payload.get("app_version", ""))[:32],
        },
    )
    return device


def create_session(
    *, user: User, device_payload: dict[str, Any], request: Any, mfa_verified: bool = False
) -> TokenPair:
    access = secrets.token_urlsafe(48)
    refresh = secrets.token_urlsafe(64)
    now = timezone.now()
    device = _device_for(user, device_payload)
    ip = request.META.get("REMOTE_ADDR", "") if request else ""
    session = Session.objects.create(
        user=user,
        device=device,
        access_token_hash=stable_hash(access, purpose="access-token"),
        access_expires_at=now + timedelta(seconds=settings.AUTH_ACCESS_TTL_SECONDS),
        refresh_expires_at=now + timedelta(seconds=settings.AUTH_REFRESH_TTL_SECONDS),
        mfa_verified_at=now if mfa_verified else None,
        ip_hash=stable_hash(ip, purpose="ip") if ip else "",
        user_agent=str(request.META.get("HTTP_USER_AGENT", ""))[:300] if request else "",
    )
    RefreshToken.objects.create(
        session=session,
        token_hash=stable_hash(refresh, purpose="refresh-token"),
        expires_at=session.refresh_expires_at,
    )
    enqueue_event(
        event_type="identity.session_created",
        aggregate_type="session",
        aggregate_id=str(session.id),
        deduplication_key=f"session-created:{session.id}",
        payload={"user_id": str(user.id), "device_id": str(device.id)},
        correlation_id=getattr(request, "correlation_id", ""),
    )
    audit(
        actor=user,
        action="session.created",
        resource_type="session",
        resource_id=str(session.id),
        request=request,
    )
    return TokenPair(access, refresh, session)


def create_pre_auth(*, user: User, device_payload: dict[str, Any], request: Any) -> str:
    token = secrets.token_urlsafe(48)
    ip = request.META.get("REMOTE_ADDR", "") if request else ""
    PreAuthChallenge.objects.create(
        user=user,
        token_hash=stable_hash(token, purpose="preauth-token"),
        device_payload=device_payload,
        ip_hash=stable_hash(ip, purpose="ip") if ip else "",
        expires_at=timezone.now() + timedelta(minutes=5),
    )
    return token


def complete_login(*, user: User, device_payload: dict[str, Any], request: Any) -> dict[str, Any]:
    if user_requires_mfa(user):
        return {
            "mfa_required": True,
            "mfa_enrollment_required": not user.mfa_methods.filter(
                confirmed_at__isnull=False
            ).exists(),
            "preauth_token": create_pre_auth(
                user=user, device_payload=device_payload, request=request
            ),
        }
    pair = create_session(user=user, device_payload=device_payload, request=request)
    return token_payload(pair)


def token_payload(pair: TokenPair) -> dict[str, Any]:
    return {
        "mfa_required": False,
        "access_token": pair.access_token,
        "refresh_token": pair.refresh_token,
        "access_expires_at": pair.session.access_expires_at.isoformat(),
        "refresh_expires_at": pair.session.refresh_expires_at.isoformat(),
        "session_id": str(pair.session.id),
    }


def rotate_refresh_token(*, raw_token: str, request: Any) -> TokenPair:
    digest = stable_hash(raw_token, purpose="refresh-token")
    reuse_detected = False
    pair: TokenPair | None = None
    with transaction.atomic():
        token = (
            RefreshToken.objects.select_for_update()
            .select_related("session__user", "session__device")
            .filter(token_hash=digest)
            .first()
        )
        if not token:
            raise AuthenticationFailed("Refresh token is invalid", code="refresh_invalid")
        session = token.session
        now = timezone.now()
        if token.used_at or token.revoked_at:
            session.revoked_at = now
            session.revoke_reason = "refresh_reuse_detected"
            session.save(update_fields=("revoked_at", "revoke_reason"))
            SecurityEvent.objects.create(
                event_type="session.refresh_reuse",
                severity="high",
                details={"session_id": str(session.id)},
            )
            reuse_detected = True
        elif token.expires_at <= now or session.revoked_at:
            raise AuthenticationFailed("Refresh token is invalid", code="refresh_invalid")
        else:
            access = secrets.token_urlsafe(48)
            refresh = secrets.token_urlsafe(64)
            replacement = RefreshToken.objects.create(
                session=session,
                token_hash=stable_hash(refresh, purpose="refresh-token"),
                expires_at=session.refresh_expires_at,
            )
            token.used_at = now
            token.replaced_by = replacement
            token.save(update_fields=("used_at", "replaced_by"))
            session.access_token_hash = stable_hash(access, purpose="access-token")
            session.access_expires_at = now + timedelta(seconds=settings.AUTH_ACCESS_TTL_SECONDS)
            session.save(update_fields=("access_token_hash", "access_expires_at", "last_seen_at"))
            audit(
                actor=session.user,
                action="session.refreshed",
                resource_type="session",
                resource_id=str(session.id),
                request=request,
            )
            pair = TokenPair(access, refresh, session)
    if reuse_detected:
        raise AuthenticationFailed("Refresh token reuse detected", code="refresh_reuse")
    if pair is None:  # pragma: no cover - defensive invariant
        raise AuthenticationFailed("Refresh token is invalid", code="refresh_invalid")
    return pair


def enroll_totp(*, raw_preauth: str, request: Any) -> tuple[MfaMethod, str, str]:
    preauth = (
        PreAuthChallenge.objects.select_related("user")
        .filter(
            token_hash=stable_hash(raw_preauth, purpose="preauth-token"),
            consumed_at__isnull=True,
            expires_at__gt=timezone.now(),
        )
        .first()
    )
    if not preauth:
        raise AuthenticationFailed("Pre-authentication token is invalid", code="preauth_invalid")
    if preauth.user.mfa_methods.filter(confirmed_at__isnull=False).exists():
        raise ApiValidationError("MFA is already enrolled", code="mfa_already_enrolled")
    secret = pyotp.random_base32()
    method = MfaMethod.objects.create(user=preauth.user, secret_encrypted=encrypt_text(secret))
    uri = pyotp.TOTP(secret).provisioning_uri(name=str(preauth.user.id), issuer_name="Arayeshi")
    audit(
        actor=preauth.user,
        action="mfa.enrollment_started",
        resource_type="mfa_method",
        resource_id=str(method.id),
        request=request,
    )
    return method, secret, uri


def verify_mfa(
    *, raw_preauth: str, code: str, method_id: str | None, request: Any
) -> tuple[TokenPair, list[str]]:
    invalid = False
    result: tuple[TokenPair, list[str]] | None = None
    with transaction.atomic():
        preauth = (
            PreAuthChallenge.objects.select_for_update()
            .select_related("user")
            .filter(
                token_hash=stable_hash(raw_preauth, purpose="preauth-token"),
                consumed_at__isnull=True,
                expires_at__gt=timezone.now(),
            )
            .first()
        )
        if not preauth:
            raise AuthenticationFailed("MFA challenge is invalid", code="mfa_invalid")
        methods = preauth.user.mfa_methods.all()
        method = (
            methods.filter(pk=method_id).first()
            if method_id
            else methods.filter(confirmed_at__isnull=False).first()
        )
        if not method:
            raise AuthenticationFailed("MFA method is invalid", code="mfa_invalid")
        preauth.attempts += 1
        recovery = None
        if method.confirmed_at:
            unused_codes = method.recovery_codes.filter(used_at__isnull=True)
            recovery = next(
                (item for item in unused_codes if check_password(code, item.code_hash)), None
            )
        totp_valid = pyotp.TOTP(method.reveal_secret()).verify(code, valid_window=1)
        if preauth.attempts > 5 or not (totp_valid or recovery):
            preauth.save(update_fields=("attempts",))
            invalid = True
        else:
            now = timezone.now()
            if recovery:
                recovery.used_at = now
                recovery.save(update_fields=("used_at",))
            recovery_codes: list[str] = []
            if not method.confirmed_at:
                method.confirmed_at = now
                for _ in range(8):
                    raw = secrets.token_hex(5)
                    recovery_codes.append(raw)
                    RecoveryCode.objects.create(method=method, code_hash=make_password(raw))
            method.last_used_at = now
            method.save(update_fields=("confirmed_at", "last_used_at"))
            preauth.consumed_at = now
            preauth.save(update_fields=("consumed_at", "attempts"))
            pair = create_session(
                user=preauth.user,
                device_payload=preauth.device_payload,
                request=request,
                mfa_verified=True,
            )
            audit(
                actor=preauth.user,
                action="mfa.verified",
                resource_type="mfa_method",
                resource_id=str(method.id),
                request=request,
            )
            result = (pair, recovery_codes)
    if invalid or result is None:
        raise AuthenticationFailed("MFA code is invalid", code="mfa_invalid")
    return result


def complete_account_merge(*, merge: AccountMergeRequest, request: Any) -> User:
    """Merge Phase 1-owned data only after both account ownership proofs are present."""
    with transaction.atomic():
        locked = (
            AccountMergeRequest.objects.select_for_update()
            .select_related("source_user", "target_user", "proof_challenge")
            .get(pk=merge.pk)
        )
        if (
            locked.status != "pending"
            or locked.proof_challenge.status != OtpChallenge.Status.VERIFIED
        ):
            raise ApiValidationError(
                "Account merge proof is incomplete", code="merge_proof_incomplete"
            )
        source = User.objects.select_for_update().get(pk=locked.source_user_id)
        target = User.objects.select_for_update().get(pk=locked.target_user_id)
        if (
            source.id == target.id
            or source.status != User.Status.ACTIVE
            or target.status != User.Status.ACTIVE
        ):
            raise ApiValidationError("Accounts cannot be merged", code="merge_invalid")

        now = timezone.now()
        source.sessions.filter(revoked_at__isnull=True).update(
            revoked_at=now,
            revoke_reason="account_merged",
        )
        for identity in source.identities.all():
            if target.identities.filter(kind=identity.kind, is_primary=True).exists():
                identity.is_primary = False
            identity.user = target
            identity.save(update_fields=("user", "is_primary"))

        source_profile = CustomerProfile.objects.filter(user=source).first()
        if source_profile:
            if CustomerProfile.objects.filter(user=target).exists():
                source_profile.delete()
            else:
                source_profile.user = target
                source_profile.save(update_fields=("user",))

        if target.addresses.filter(is_default=True).exists():
            source.addresses.filter(is_default=True).update(is_default=False)
        Address.objects.filter(user=source).update(user=target)

        source_beauty = BeautyProfile.objects.filter(user=source).first()
        target_beauty = BeautyProfile.objects.filter(user=target).first()
        for consent in Consent.objects.filter(user=source).select_related("document"):
            target_consent = Consent.objects.filter(user=target, document=consent.document).first()
            if target_consent:
                if source_beauty and source_beauty.consent_id == consent.id:
                    source_beauty.consent = target_consent
                    source_beauty.save(update_fields=("consent",))
                consent.delete()
            else:
                consent.user = target
                consent.save(update_fields=("user",))
        if source_beauty:
            if target_beauty:
                source_beauty.delete()
            else:
                source_beauty.user = target
                source_beauty.save(update_fields=("user",))

        for preference in NotificationPreference.objects.filter(user=source):
            if NotificationPreference.objects.filter(
                user=target,
                purpose=preference.purpose,
                channel=preference.channel,
            ).exists():
                preference.delete()
            else:
                preference.user = target
                preference.save(update_fields=("user",))

        for upload in source.uploads.all():
            duplicate = target.uploads.filter(
                sha256=upload.sha256,
                purpose=upload.purpose,
            ).exists()
            if duplicate:
                upload.status = "expired"
                upload.save(update_fields=("status",))
            else:
                upload.owner = target
                upload.save(update_fields=("owner",))
        source.notification_deliveries.update(user=target)
        source.status = User.Status.DELETED
        source.is_active = False
        source.save(update_fields=("status", "is_active", "updated_at"))
        locked.status = "completed"
        locked.completed_at = now
        locked.save(update_fields=("status", "completed_at"))
        audit(
            actor=target,
            action="account.merged",
            resource_type="user",
            resource_id=str(source.id),
            request=request,
            metadata={"target_user_id": str(target.id)},
        )
        enqueue_event(
            event_type="identity.accounts_merged",
            aggregate_type="user",
            aggregate_id=str(target.id),
            deduplication_key=f"account-merged:{locked.id}",
            payload={"source_user_id": str(source.id), "target_user_id": str(target.id)},
            correlation_id=getattr(request, "correlation_id", ""),
        )
        return target
