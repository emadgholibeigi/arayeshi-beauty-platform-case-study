from __future__ import annotations

import uuid
from typing import Any, cast

from django.conf import settings
from django.db import transaction
from django.middleware.csrf import get_token
from django.utils import timezone
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.exceptions import (
    AuthenticationFailed,
    NotFound,
    PermissionDenied,
    ValidationError,
)
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from core.models import AuditEvent
from core.services import IdempotencyConflict, audit, enqueue_event, run_idempotent
from notifications.models import NotificationPreference

from ..models import (
    AccountMergeRequest,
    Address,
    BeautyProfile,
    Consent,
    ConsentDocument,
    CustomerProfile,
    Identity,
    OtpChallenge,
    PrivacyRequest,
    Role,
    RoleAssignment,
    Session,
    User,
)
from ..policies import evaluate_access
from ..services import (
    complete_account_merge,
    complete_login,
    enroll_totp,
    normalize_identifier,
    request_otp,
    rotate_refresh_token,
    token_payload,
    verify_mfa,
    verify_otp,
)
from ..throttles import OtpRequestThrottle, OtpVerifyThrottle
from .serializers import (
    AccountMergeRequestSerializer,
    AccountMergeVerifySerializer,
    AddressSerializer,
    BeautyProfileSerializer,
    ConsentActionSerializer,
    ConsentDocumentSerializer,
    ConsoleUserUpdateSerializer,
    EmptySerializer,
    IdentityLinkRequestSerializer,
    IdentityLinkVerifySerializer,
    MfaEnrollSerializer,
    MfaVerifySerializer,
    NotificationPreferenceSerializer,
    OtpRequestSerializer,
    OtpVerifySerializer,
    ProfileSerializer,
    RefreshSerializer,
    RoleAssignmentSerializer,
    identity_payload,
    session_payload,
)


def _require_access(request: Request, resource: str, action: str) -> None:
    session = request.auth
    if not getattr(session, "mfa_verified_at", None):
        raise PermissionDenied("A recently MFA-verified session is required")
    if request.user.is_superuser:
        return
    decision = evaluate_access(user=request.user, resource=resource, action=action)
    if not decision.allowed:
        raise PermissionDenied("This action is outside the assigned role and scope")


def _set_auth_cookies(response: Response, payload: dict[str, Any], request: Request) -> None:
    response.set_cookie(
        "arayeshi_access",
        payload["access_token"],
        max_age=settings.AUTH_ACCESS_TTL_SECONDS,
        httponly=True,
        secure=settings.AUTH_COOKIE_SECURE,
        samesite="Lax",
        path="/",
    )
    response.set_cookie(
        "arayeshi_refresh",
        payload["refresh_token"],
        max_age=settings.AUTH_REFRESH_TTL_SECONDS,
        httponly=True,
        secure=settings.AUTH_COOKIE_SECURE,
        samesite="Lax",
        path="/api/v1/auth/refresh",
    )
    get_token(request)


def _client_response(
    payload: dict[str, Any], *, client_type: str, request: Request, status_code: int = 200
) -> Response:
    body = dict(payload)
    response = Response(body, status=status_code)
    if client_type == "web" and not payload.get("mfa_required"):
        _set_auth_cookies(response, payload, request)
        body.pop("access_token", None)
        body.pop("refresh_token", None)
        body["cookie_session"] = True
        response.data = body
    return response


class OtpRequestView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]
    throttle_classes = [OtpRequestThrottle]
    serializer_class = OtpRequestSerializer

    @extend_schema(request=OtpRequestSerializer)
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        challenge_id, expires_in = request_otp(
            identifier=serializer.validated_data["identifier"],
            purpose=serializer.validated_data["purpose"],
            request=request,
        )
        return Response(
            {
                "challenge_id": challenge_id,
                "status": "accepted",
                "message": "If the destination is eligible, a code will be delivered.",
                "expires_in": expires_in,
            },
            status=status.HTTP_202_ACCEPTED,
        )


class OtpVerifyView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]
    throttle_classes = [OtpVerifyThrottle]
    serializer_class = OtpVerifySerializer

    @extend_schema(request=OtpVerifySerializer)
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        eligible = OtpChallenge.objects.filter(
            pk=serializer.validated_data["challenge_id"],
            purpose__in=(OtpChallenge.Purpose.LOGIN, OtpChallenge.Purpose.RECOVERY),
        ).exists()
        if not eligible:
            raise AuthenticationFailed("Code is invalid or expired", code="otp_invalid")
        user, challenge = verify_otp(
            challenge_id=str(serializer.validated_data["challenge_id"]),
            code=serializer.validated_data["code"],
            request=request,
        )
        if challenge.purpose not in {"login", "recovery"}:
            raise ValidationError("Challenge purpose cannot create a session")
        payload = complete_login(
            user=user,
            device_payload=serializer.validated_data["device"],
            request=request,
        )
        return _client_response(
            payload, client_type=serializer.validated_data["client_type"], request=request
        )


class RefreshView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]
    serializer_class = RefreshSerializer

    @extend_schema(request=RefreshSerializer)
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        raw = serializer.validated_data.get("refresh_token") or request.COOKIES.get(
            "arayeshi_refresh", ""
        )
        if not raw:
            raise ValidationError({"refresh_token": "Refresh token is required"})
        pair = rotate_refresh_token(raw_token=raw, request=request)
        return _client_response(
            token_payload(pair),
            client_type=serializer.validated_data["client_type"],
            request=request,
        )


class LogoutView(APIView):  # type: ignore[misc]
    serializer_class = EmptySerializer

    @extend_schema(request=None)
    def post(self, request: Request) -> Response:
        session: Session = request.auth
        session.revoked_at = timezone.now()
        session.revoke_reason = "user_logout"
        session.save(update_fields=("revoked_at", "revoke_reason"))
        audit(
            actor=request.user,
            action="session.revoked",
            resource_type="session",
            resource_id=str(session.id),
            request=request,
        )
        response = Response(status=status.HTTP_204_NO_CONTENT)
        response.delete_cookie("arayeshi_access", path="/")
        response.delete_cookie("arayeshi_refresh", path="/api/v1/auth/refresh")
        return response


class MfaEnrollView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]
    serializer_class = MfaEnrollSerializer

    @extend_schema(request=MfaEnrollSerializer)
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        method, secret, uri = enroll_totp(
            raw_preauth=serializer.validated_data["preauth_token"], request=request
        )
        return Response(
            {"method_id": method.id, "secret": secret, "provisioning_uri": uri}, status=201
        )


class MfaVerifyView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]
    serializer_class = MfaVerifySerializer

    @extend_schema(request=MfaVerifySerializer)
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        pair, recovery_codes = verify_mfa(
            raw_preauth=serializer.validated_data["preauth_token"],
            code=serializer.validated_data["code"],
            method_id=str(serializer.validated_data.get("method_id", "")) or None,
            request=request,
        )
        payload = token_payload(pair)
        if recovery_codes:
            payload["recovery_codes"] = recovery_codes
        return _client_response(
            payload, client_type=serializer.validated_data["client_type"], request=request
        )


class MeView(APIView):  # type: ignore[misc]
    serializer_class = ProfileSerializer

    def get(self, request: Request) -> Response:
        profile = CustomerProfile.objects.filter(user=request.user).first()
        assignments = request.user.role_assignments.select_related("role").all()
        return Response(
            {
                "id": request.user.id,
                "status": request.user.status,
                "identities": [identity_payload(item) for item in request.user.identities.all()],
                "profile": self.serializer_class(profile).data if profile else None,
                "roles": [
                    {
                        "code": item.role.code,
                        "scope_type": item.scope_type,
                        "scope_id": item.scope_id,
                        "valid_to": item.valid_to,
                        "active": item.active,
                    }
                    for item in assignments
                ],
                "mfa_enabled": request.user.mfa_methods.filter(confirmed_at__isnull=False).exists(),
            }
        )

    @extend_schema(request=ProfileSerializer)
    def patch(self, request: Request) -> Response:
        profile, _ = CustomerProfile.objects.get_or_create(user=request.user)
        serializer = self.serializer_class(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        audit(
            actor=request.user,
            action="profile.updated",
            resource_type="customer_profile",
            resource_id=str(request.user.id),
            request=request,
        )
        return Response(serializer.data)


class IdentityListView(APIView):  # type: ignore[misc]
    serializer_class = IdentityLinkRequestSerializer

    def get(self, request: Request) -> Response:
        return Response([identity_payload(item) for item in request.user.identities.all()])

    @extend_schema(request=IdentityLinkRequestSerializer)
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        challenge_id, expires_in = request_otp(
            identifier=serializer.validated_data["identifier"],
            purpose="link_identity",
            user=request.user,
            request=request,
        )
        return Response(
            {"challenge_id": challenge_id, "status": "accepted", "expires_in": expires_in},
            status=202,
        )


class IdentityLinkVerifyView(APIView):  # type: ignore[misc]
    serializer_class = IdentityLinkVerifySerializer

    @extend_schema(request=IdentityLinkVerifySerializer)
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        user, challenge = verify_otp(
            challenge_id=str(serializer.validated_data["challenge_id"]),
            code=serializer.validated_data["code"],
            request=request,
        )
        if user.id != request.user.id or challenge.purpose != "link_identity":
            raise ValidationError("Identity challenge does not belong to this account")
        return Response([identity_payload(item) for item in user.identities.all()])


class SessionListView(APIView):  # type: ignore[misc]
    serializer_class = EmptySerializer

    @extend_schema(operation_id="v1_me_sessions_list")
    def get(self, request: Request) -> Response:
        sessions = request.user.sessions.select_related("device").order_by("-created_at")
        return Response([session_payload(item, current_id=request.auth.id) for item in sessions])

    @extend_schema(operation_id="v1_me_sessions_revoke_all", request=None)
    def delete(self, request: Request) -> Response:
        now = timezone.now()
        sessions = request.user.sessions.filter(revoked_at__isnull=True)
        count = sessions.update(revoked_at=now, revoke_reason="user_revoke_all")
        audit(
            actor=request.user,
            action="session.revoke_all",
            resource_type="session",
            request=request,
            metadata={"count": count},
        )
        response = Response({"revoked": count})
        response.delete_cookie("arayeshi_access", path="/")
        response.delete_cookie("arayeshi_refresh", path="/api/v1/auth/refresh")
        return response


class SessionDetailView(APIView):  # type: ignore[misc]
    serializer_class = EmptySerializer

    @extend_schema(operation_id="v1_me_sessions_revoke", request=None)
    def delete(self, request: Request, session_id: str) -> Response:
        session = request.user.sessions.filter(pk=session_id).first()
        if not session:
            raise NotFound()
        if not session.revoked_at:
            session.revoked_at = timezone.now()
            session.revoke_reason = "user_revoked"
            session.save(update_fields=("revoked_at", "revoke_reason"))
        audit(
            actor=request.user,
            action="session.revoked",
            resource_type="session",
            resource_id=str(session.id),
            request=request,
        )
        return Response(status=204)


class AddressListView(APIView):  # type: ignore[misc]
    serializer_class = AddressSerializer

    def get(self, request: Request) -> Response:
        return Response(self.serializer_class(request.user.addresses.all(), many=True).data)

    @extend_schema(request=AddressSerializer)
    @transaction.atomic
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        if serializer.validated_data.get("is_default"):
            request.user.addresses.filter(is_default=True).update(is_default=False)
        address = serializer.save(user=request.user)
        audit(
            actor=request.user,
            action="address.created",
            resource_type="address",
            resource_id=str(address.id),
            request=request,
        )
        return Response(self.serializer_class(address).data, status=201)


class AddressDetailView(APIView):  # type: ignore[misc]
    serializer_class = AddressSerializer

    def _get(self, request: Request, address_id: str) -> Address:
        address = request.user.addresses.filter(pk=address_id).first()
        if not address:
            raise NotFound()
        return cast(Address, address)

    @extend_schema(request=AddressSerializer)
    @transaction.atomic
    def patch(self, request: Request, address_id: str) -> Response:
        address = self._get(request, address_id)
        serializer = self.serializer_class(address, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        if serializer.validated_data.get("is_default"):
            request.user.addresses.exclude(pk=address.id).filter(is_default=True).update(
                is_default=False
            )
        address = serializer.save()
        audit(
            actor=request.user,
            action="address.updated",
            resource_type="address",
            resource_id=str(address.id),
            request=request,
        )
        return Response(self.serializer_class(address).data)

    def delete(self, request: Request, address_id: str) -> Response:
        address = self._get(request, address_id)
        resource_id = str(address.id)
        address.delete()
        audit(
            actor=request.user,
            action="address.deleted",
            resource_type="address",
            resource_id=resource_id,
            request=request,
        )
        return Response(status=204)


class ConsentDocumentListView(APIView):  # type: ignore[misc]
    serializer_class = ConsentDocumentSerializer

    def get(self, request: Request) -> Response:
        documents = ConsentDocument.objects.filter(retired_at__isnull=True).order_by(
            "purpose", "-effective_at"
        )
        granted = set(
            request.user.consents.filter(withdrawn_at__isnull=True).values_list(
                "document_id", flat=True
            )
        )
        data = self.serializer_class(documents, many=True).data
        for item in data:
            item["granted"] = item["id"] in granted
        return Response(data)


class ConsentGrantView(APIView):  # type: ignore[misc]
    serializer_class = ConsentActionSerializer

    @extend_schema(request=ConsentActionSerializer)
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        key = request.headers.get("Idempotency-Key", "")
        if not key:
            raise ValidationError({"Idempotency-Key": "Header is required"})

        def operation() -> tuple[int, dict[str, Any]]:
            document = ConsentDocument.objects.filter(
                pk=serializer.validated_data["document_id"], retired_at__isnull=True
            ).first()
            if not document:
                raise NotFound("Consent document not found")
            consent, _ = Consent.objects.update_or_create(
                user=request.user,
                document=document,
                defaults={
                    "withdrawn_at": None,
                    "evidence": {"correlation_id": request.correlation_id},
                },
            )
            audit(
                actor=request.user,
                action="consent.granted",
                resource_type="consent",
                resource_id=str(consent.id),
                request=request,
            )
            enqueue_event(
                event_type="privacy.consent_granted",
                aggregate_type="consent",
                aggregate_id=str(consent.id),
                deduplication_key=f"consent-granted:{consent.id}:{document.version}",
                payload={
                    "user_id": str(request.user.id),
                    "purpose": document.purpose,
                    "version": document.version,
                },
                correlation_id=request.correlation_id,
            )
            return 200, {
                "id": str(consent.id),
                "purpose": document.purpose,
                "version": document.version,
                "active": True,
            }

        try:
            status_code, body, replayed = run_idempotent(
                user=request.user,
                key=key,
                scope="consent.grant",
                payload=serializer.validated_data,
                operation=operation,
            )
        except IdempotencyConflict as exc:
            raise ValidationError(str(exc), code="idempotency_conflict") from exc
        response = Response(body, status=status_code)
        response["Idempotency-Replayed"] = str(replayed).lower()
        return response


class ConsentWithdrawView(APIView):  # type: ignore[misc]
    serializer_class = ConsentActionSerializer

    @extend_schema(request=ConsentActionSerializer)
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        consent = request.user.consents.filter(
            document_id=serializer.validated_data["document_id"], withdrawn_at__isnull=True
        ).first()
        if not consent:
            raise NotFound("Active consent not found")
        if consent.document.required:
            raise ValidationError(
                "Required service consent cannot be withdrawn while the account is active"
            )
        consent.withdrawn_at = timezone.now()
        consent.save(update_fields=("withdrawn_at",))
        if consent.document.purpose == "beauty_profile":
            BeautyProfile.objects.filter(user=request.user).delete()
        audit(
            actor=request.user,
            action="consent.withdrawn",
            resource_type="consent",
            resource_id=str(consent.id),
            request=request,
        )
        return Response({"id": consent.id, "active": False})


class BeautyProfileView(APIView):  # type: ignore[misc]
    serializer_class = BeautyProfileSerializer

    def get(self, request: Request) -> Response:
        profile = BeautyProfile.objects.filter(user=request.user).first()
        if not profile:
            return Response({"self_reported_data": None})
        return Response(
            {
                "id": profile.id,
                "consent_id": profile.consent_id,
                "self_reported_data": profile.self_reported_data,
                "updated_at": profile.updated_at,
            }
        )

    @extend_schema(request=BeautyProfileSerializer)
    def put(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        consent = request.user.consents.filter(
            pk=serializer.validated_data["consent_id"],
            withdrawn_at__isnull=True,
            document__purpose="beauty_profile",
        ).first()
        if not consent:
            raise ValidationError({"consent_id": "Active beauty profile consent is required"})
        profile, _ = BeautyProfile.objects.update_or_create(
            user=request.user,
            defaults={
                "consent": consent,
                "self_reported_data": serializer.validated_data["self_reported_data"],
            },
        )
        audit(
            actor=request.user,
            action="beauty_profile.updated",
            resource_type="beauty_profile",
            resource_id=str(profile.id),
            request=request,
        )
        return Response(
            {
                "id": profile.id,
                "consent_id": consent.id,
                "self_reported_data": profile.self_reported_data,
            }
        )

    def delete(self, request: Request) -> Response:
        count, _ = BeautyProfile.objects.filter(user=request.user).delete()
        audit(
            actor=request.user,
            action="beauty_profile.deleted",
            resource_type="beauty_profile",
            request=request,
            metadata={"deleted": bool(count)},
        )
        return Response(status=204)


class NotificationPreferenceView(APIView):  # type: ignore[misc]
    serializer_class = NotificationPreferenceSerializer

    def get(self, request: Request) -> Response:
        return Response(
            self.serializer_class(request.user.notification_preferences.all(), many=True).data
        )

    @extend_schema(request=NotificationPreferenceSerializer)
    def put(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        preference, _ = NotificationPreference.objects.update_or_create(
            user=request.user,
            purpose=serializer.validated_data["purpose"],
            channel=serializer.validated_data["channel"],
            defaults={
                "enabled": serializer.validated_data.get("enabled", True),
                "quiet_hours": serializer.validated_data.get("quiet_hours", {}),
            },
        )
        audit(
            actor=request.user,
            action="notification.preference_updated",
            resource_type="notification_preference",
            resource_id=str(preference.id),
            request=request,
        )
        return Response(self.serializer_class(preference).data)


class PrivacyRequestListView(APIView):  # type: ignore[misc]
    serializer_class = EmptySerializer

    def get(self, request: Request) -> Response:
        return Response(
            [
                {
                    "id": item.id,
                    "kind": item.kind,
                    "status": item.status,
                    "execute_after": item.execute_after,
                    "created_at": item.created_at,
                }
                for item in request.user.privacy_requests.order_by("-created_at")
            ]
        )


class PrivacyExportView(APIView):  # type: ignore[misc]
    serializer_class = EmptySerializer

    @extend_schema(request=None)
    def post(self, request: Request) -> Response:
        profile = CustomerProfile.objects.filter(user=request.user).first()
        result = {
            "generated_at": timezone.now().isoformat(),
            "user_id": str(request.user.id),
            "identities": [identity_payload(item) for item in request.user.identities.all()],
            "profile": ProfileSerializer(profile).data if profile else None,
            "addresses": AddressSerializer(request.user.addresses.all(), many=True).data,
            "consents": [
                {
                    "purpose": item.document.purpose,
                    "version": item.document.version,
                    "granted_at": item.granted_at,
                    "withdrawn_at": item.withdrawn_at,
                }
                for item in request.user.consents.select_related("document")
            ],
        }
        privacy_request = PrivacyRequest.objects.create(
            user=request.user,
            kind=PrivacyRequest.Kind.EXPORT,
            status="completed",
            result=result,
            completed_at=timezone.now(),
        )
        audit(
            actor=request.user,
            action="privacy.exported",
            resource_type="privacy_request",
            resource_id=str(privacy_request.id),
            request=request,
        )
        return Response(
            {"id": privacy_request.id, "status": privacy_request.status, "data": result}, status=201
        )


class PrivacyDeleteView(APIView):  # type: ignore[misc]
    serializer_class = EmptySerializer

    @extend_schema(request=None)
    def post(self, request: Request) -> Response:
        execute_after = PrivacyRequest.deletion_deadline()
        privacy_request = PrivacyRequest.objects.create(
            user=request.user,
            kind=PrivacyRequest.Kind.DELETE,
            status="cooling_period",
            execute_after=execute_after,
        )
        enqueue_event(
            event_type="privacy.deletion_requested",
            aggregate_type="privacy_request",
            aggregate_id=str(privacy_request.id),
            deduplication_key=f"privacy-delete:{privacy_request.id}",
            payload={
                "user_id": str(request.user.id),
                "execute_after": execute_after.isoformat(),
            },
            correlation_id=request.correlation_id,
        )
        audit(
            actor=request.user,
            action="privacy.deletion_requested",
            resource_type="privacy_request",
            resource_id=str(privacy_request.id),
            request=request,
        )
        return Response(
            {
                "id": privacy_request.id,
                "status": privacy_request.status,
                "execute_after": privacy_request.execute_after,
            },
            status=202,
        )


class AccessDecisionView(APIView):  # type: ignore[misc]
    serializer_class = EmptySerializer

    def post(self, request: Request) -> Response:
        resource = str(request.data.get("resource", ""))
        action = str(request.data.get("action", ""))
        if not resource or not action:
            raise ValidationError({"resource": "resource and action are required"})
        decision = evaluate_access(
            user=request.user,
            resource=resource,
            action=action,
            attributes=request.data.get("attributes", {}),
        )
        audit(
            actor=request.user,
            action="access.evaluated",
            resource_type=resource,
            request=request,
            outcome="allowed" if decision.allowed else "denied",
            metadata={
                "permission": decision.permission,
                "matched_role": decision.matched_role,
                "matched_scope": decision.matched_scope,
            },
        )
        return Response(decision.__dict__, status=200 if decision.allowed else 403)


class AuditEventListView(APIView):  # type: ignore[misc]
    serializer_class = EmptySerializer

    def get(self, request: Request) -> Response:
        _require_access(request, "audit", "read")
        events = AuditEvent.objects.all()[:100]
        return Response(
            [
                {
                    "id": item.id,
                    "occurred_at": item.occurred_at,
                    "actor_id": item.actor_id,
                    "action": item.action,
                    "resource_type": item.resource_type,
                    "resource_id": item.resource_id,
                    "outcome": item.outcome,
                    "reason": item.reason,
                    "correlation_id": item.correlation_id,
                    "metadata": item.metadata,
                }
                for item in events
            ]
        )


class AccountMergeRequestView(APIView):  # type: ignore[misc]
    serializer_class = AccountMergeRequestSerializer

    @extend_schema(request=AccountMergeRequestSerializer)
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            kind, normalized = normalize_identifier(serializer.validated_data["identifier"])
        except ValueError:
            return Response(
                {"merge_id": uuid.uuid4(), "challenge_id": uuid.uuid4(), "status": "accepted"},
                status=202,
            )
        identity = (
            Identity.objects.select_related("user")
            .filter(
                kind=kind,
                value_hash=Identity.lookup_hash(kind, normalized),
            )
            .first()
        )
        if not identity or identity.user_id == request.user.id or not identity.user.is_active:
            return Response(
                {"merge_id": uuid.uuid4(), "challenge_id": uuid.uuid4(), "status": "accepted"},
                status=202,
            )
        challenge_id, expires_in = request_otp(
            identifier=normalized,
            purpose=OtpChallenge.Purpose.ACCOUNT_MERGE,
            user=identity.user,
            request=request,
        )
        challenge = OtpChallenge.objects.get(pk=challenge_id)
        merge = AccountMergeRequest.objects.create(
            source_user=identity.user,
            target_user=request.user,
            proof_challenge=challenge,
        )
        audit(
            actor=request.user,
            action="account.merge_requested",
            resource_type="account_merge",
            resource_id=str(merge.id),
            request=request,
        )
        return Response(
            {
                "merge_id": merge.id,
                "challenge_id": challenge.id,
                "status": "accepted",
                "expires_in": expires_in,
            },
            status=202,
        )


class AccountMergeVerifyView(APIView):  # type: ignore[misc]
    serializer_class = AccountMergeVerifySerializer

    @extend_schema(request=AccountMergeVerifySerializer)
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        merge = (
            AccountMergeRequest.objects.select_related("proof_challenge")
            .filter(
                pk=serializer.validated_data["merge_id"],
                target_user=request.user,
                proof_challenge_id=serializer.validated_data["challenge_id"],
                status="pending",
            )
            .first()
        )
        if not merge:
            raise ValidationError("Merge proof is invalid or expired")
        proven_user, challenge = verify_otp(
            challenge_id=str(serializer.validated_data["challenge_id"]),
            code=serializer.validated_data["code"],
            request=request,
        )
        if (
            challenge.purpose != OtpChallenge.Purpose.ACCOUNT_MERGE
            or proven_user.id != merge.source_user_id
        ):
            raise ValidationError("Merge proof is invalid or expired")
        target = complete_account_merge(merge=merge, request=request)
        return Response({"merge_id": merge.id, "status": "completed", "user_id": target.id})


class RoleListView(APIView):  # type: ignore[misc]
    serializer_class = EmptySerializer

    def get(self, request: Request) -> Response:
        _require_access(request, "access", "manage")
        roles = Role.objects.prefetch_related("permissions").order_by("code")
        return Response(
            [
                {
                    "code": role.code,
                    "name": role.name,
                    "risk_level": role.risk_level,
                    "requires_mfa": role.requires_mfa,
                    "permissions": sorted(role.permissions.values_list("code", flat=True)),
                }
                for role in roles
            ]
        )


class RoleAssignmentListView(APIView):  # type: ignore[misc]
    serializer_class = RoleAssignmentSerializer

    def get(self, request: Request) -> Response:
        _require_access(request, "access", "manage")
        assignments = RoleAssignment.objects.select_related("user", "role", "granted_by")[:200]
        return Response([self._payload(item) for item in assignments])

    @extend_schema(request=RoleAssignmentSerializer)
    def post(self, request: Request) -> Response:
        _require_access(request, "access", "manage")
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = User.objects.filter(pk=serializer.validated_data["user_id"], is_active=True).first()
        role = Role.objects.filter(code=serializer.validated_data["role_code"]).first()
        if not user or not role:
            raise ValidationError("User or role is invalid")
        assignment, created = RoleAssignment.objects.update_or_create(
            user=user,
            role=role,
            scope_type=serializer.validated_data["scope_type"],
            scope_id=serializer.validated_data["scope_id"],
            defaults={
                "valid_to": serializer.validated_data.get("valid_to"),
                "suspended_at": None,
                "granted_by": request.user,
                "reason": serializer.validated_data["reason"],
            },
        )
        audit(
            actor=request.user,
            action="access.assignment_granted",
            resource_type="role_assignment",
            resource_id=str(assignment.id),
            request=request,
            metadata={"user_id": str(user.id), "role": role.code},
        )
        return Response(self._payload(assignment), status=201 if created else 200)

    @staticmethod
    def _payload(item: RoleAssignment) -> dict[str, Any]:
        return {
            "id": item.id,
            "user_id": item.user_id,
            "role_code": item.role.code,
            "scope_type": item.scope_type,
            "scope_id": item.scope_id,
            "valid_from": item.valid_from,
            "valid_to": item.valid_to,
            "suspended_at": item.suspended_at,
            "reason": item.reason,
            "active": item.active,
        }


class RoleAssignmentDetailView(APIView):  # type: ignore[misc]
    serializer_class = EmptySerializer

    @extend_schema(request=None)
    def delete(self, request: Request, assignment_id: str) -> Response:
        _require_access(request, "access", "manage")
        assignment = RoleAssignment.objects.select_related("role").filter(pk=assignment_id).first()
        if not assignment:
            raise NotFound()
        assignment.suspended_at = timezone.now()
        assignment.reason = f"{assignment.reason}; revoked_by={request.user.id}"
        assignment.save(update_fields=("suspended_at", "reason"))
        audit(
            actor=request.user,
            action="access.assignment_suspended",
            resource_type="role_assignment",
            resource_id=str(assignment.id),
            request=request,
        )
        return Response(status=204)


def _console_user_payload(user: User) -> dict[str, Any]:
    profile = getattr(user, "customer_profile", None)
    return {
        "id": str(user.id),
        "identities": [identity_payload(item) for item in user.identities.all()],
        "display_name": profile.display_name if profile else "",
        "status": user.status,
        "is_staff": user.is_staff,
        "locale": user.locale,
        "date_joined": user.date_joined,
        "active_sessions": user.sessions.filter(revoked_at__isnull=True).count(),
        "addresses": user.addresses.count(),
        "orders": user.orders.count(),
        "tickets": user.support_tickets.count(),
        "role_assignments": list(
            user.role_assignments.select_related("role").values(
                "id", "role__code", "scope_type", "scope_id", "valid_to", "suspended_at"
            )
        ),
    }


class ConsoleUserListView(APIView):  # type: ignore[misc]
    serializer_class = EmptySerializer

    @extend_schema(operation_id="console_users_list", responses=EmptySerializer)
    def get(self, request: Request) -> Response:
        _require_access(request, "user", "manage")
        users = User.objects.prefetch_related("identities", "role_assignments__role")
        query = request.query_params.get("q", "").strip()
        status_filter = request.query_params.get("status", "").strip()
        if query:
            users = users.filter(
                identities__masked_value__icontains=query
            ).distinct()
        if status_filter:
            users = users.filter(status=status_filter)
        return Response({"results": [_console_user_payload(item) for item in users[:200]]})


class ConsoleUserDetailView(APIView):  # type: ignore[misc]
    serializer_class = ConsoleUserUpdateSerializer

    @extend_schema(operation_id="console_users_retrieve", responses=EmptySerializer)
    def get(self, request: Request, user_id: str) -> Response:
        _require_access(request, "user", "manage")
        user = User.objects.prefetch_related("identities", "role_assignments__role").filter(
            pk=user_id
        ).first()
        if user is None:
            raise NotFound("User was not found")
        return Response(_console_user_payload(user))

    @extend_schema(
        operation_id="console_users_update",
        request=ConsoleUserUpdateSerializer,
        responses=EmptySerializer,
    )
    @transaction.atomic
    def patch(self, request: Request, user_id: str) -> Response:
        _require_access(request, "user", "manage")
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = User.objects.select_for_update().filter(pk=user_id).first()
        if user is None:
            raise NotFound("User was not found")
        if user.id == request.user.id and serializer.validated_data["status"] != "active":
            raise ValidationError("You cannot suspend your own active administration account")
        previous = user.status
        user.status = serializer.validated_data["status"]
        user.is_active = user.status == User.Status.ACTIVE
        user.save(update_fields=("status", "is_active", "updated_at"))
        if serializer.validated_data["revoke_sessions"]:
            user.sessions.filter(revoked_at__isnull=True).update(
                revoked_at=timezone.now(), revoke_reason="administrative_status_change"
            )
        audit(
            actor=request.user,
            action="user.status_changed",
            resource_type="user",
            resource_id=str(user.id),
            request=request,
            reason=serializer.validated_data["reason"],
            metadata={"from": previous, "to": user.status},
        )
        return Response(_console_user_payload(user))
