from __future__ import annotations

import uuid

from django.http import HttpRequest, HttpResponse
from django.middleware.csrf import CsrfViewMiddleware
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed, PermissionDenied
from rest_framework.request import Request

from core.crypto import stable_hash

from .models import Session


def _dummy_get_response(request: HttpRequest) -> HttpResponse:
    return HttpResponse()


class OpaqueTokenAuthentication(BaseAuthentication):  # type: ignore[misc]
    def authenticate_header(self, request: Request) -> str:
        return 'Bearer realm="api"'

    def authenticate(self, request: Request) -> tuple[object, Session] | None:
        header = request.headers.get("Authorization", "")
        cookie_token = request.COOKIES.get("arayeshi_access", "")
        token = ""
        cookie_auth = False
        if header.startswith("Bearer "):
            token = header[7:].strip()
        elif cookie_token:
            token = cookie_token
            cookie_auth = True
        if not token:
            return None
        digest = stable_hash(token, purpose="access-token")
        session = (
            Session.objects.select_related("user", "device")
            .filter(access_token_hash=digest)
            .first()
        )
        if not session or not session.is_active or not session.user.is_active:
            raise AuthenticationFailed("Session is invalid or expired", code="session_invalid")
        if cookie_auth and request.method not in {"GET", "HEAD", "OPTIONS", "TRACE"}:
            raw_request = request._request
            check = CsrfViewMiddleware(_dummy_get_response)
            check.process_request(raw_request)
            reason = check.process_view(raw_request, _dummy_get_response, (), {})
            if reason:
                raise PermissionDenied(f"CSRF validation failed: {reason}", code="csrf_failed")
        return session.user, session


class IdentityPasswordBackend:
    def authenticate(
        self,
        request: object,
        username: str | None = None,
        password: str | None = None,
        **kwargs: object,
    ) -> object | None:
        if not username or not password:
            return None
        from .models import Identity

        kind = Identity.Kind.EMAIL if "@" in username else Identity.Kind.PHONE
        identity = (
            Identity.objects.select_related("user")
            .filter(
                kind=kind,
                value_hash=Identity.lookup_hash(kind, username),
            )
            .first()
        )
        if identity and identity.user.check_password(password) and identity.user.is_active:
            return identity.user
        return None

    def get_user(self, user_id: object) -> object | None:
        from .models import User

        if not isinstance(user_id, (str, uuid.UUID)):
            return None
        return User.objects.filter(pk=user_id).first()
