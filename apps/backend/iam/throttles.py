from __future__ import annotations

from rest_framework.request import Request
from rest_framework.throttling import SimpleRateThrottle

from core.crypto import stable_hash


class OtpRequestThrottle(SimpleRateThrottle):  # type: ignore[misc]
    scope = "otp_request"

    def get_cache_key(self, request: Request, view: object) -> str:
        identifier = str(request.data.get("identifier", "")).strip().lower()
        ident = self.get_ident(request)
        digest = stable_hash(f"{ident}:{identifier}", purpose="otp-throttle")
        return str(self.cache_format % {"scope": self.scope, "ident": digest})


class OtpVerifyThrottle(SimpleRateThrottle):  # type: ignore[misc]
    scope = "otp_verify"

    def get_cache_key(self, request: Request, view: object) -> str:
        challenge = str(request.data.get("challenge_id", ""))
        digest = stable_hash(
            f"{self.get_ident(request)}:{challenge}", purpose="otp-verify-throttle"
        )
        return str(self.cache_format % {"scope": self.scope, "ident": digest})


class UploadThrottle(SimpleRateThrottle):  # type: ignore[misc]
    scope = "upload"

    def get_cache_key(self, request: Request, view: object) -> str:
        ident = str(getattr(request.user, "pk", self.get_ident(request)))
        return str(self.cache_format % {"scope": self.scope, "ident": ident})
