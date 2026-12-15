from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any

from django.conf import settings


class ProviderError(RuntimeError):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        super().__init__(message)


@dataclass(frozen=True)
class PaymentRequestResult:
    reference: str
    redirect_url: str
    raw_status: str


@dataclass(frozen=True)
class PaymentVerifyResult:
    captured: bool
    reference: str
    card_hash: str = ""
    raw_status: str = ""


def _post_json(url: str, payload: dict[str, Any], *, timeout: float = 8.0) -> dict[str, Any]:
    request = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Accept": "application/json", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:  # noqa: S310
            return json.loads(response.read().decode("utf-8"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError) as exc:
        raise ProviderError("provider_unavailable", "Payment provider request failed") from exc


class ZarinpalProvider:
    code = "zarinpal"

    def __init__(self) -> None:
        self.merchant_id = str(getattr(settings, "ZARINPAL_MERCHANT_ID", "")).strip()
        self.request_url = str(
            getattr(
                settings,
                "ZARINPAL_REQUEST_URL",
                "https://api.zarinpal.com/pg/v4/payment/request.json",
            )
        )
        self.verify_url = str(
            getattr(
                settings,
                "ZARINPAL_VERIFY_URL",
                "https://api.zarinpal.com/pg/v4/payment/verify.json",
            )
        )
        self.gateway_url = str(
            getattr(settings, "ZARINPAL_GATEWAY_URL", "https://www.zarinpal.com/pg/StartPay/")
        )
        self.callback_url = str(getattr(settings, "ZARINPAL_CALLBACK_URL", "")).strip()

    @property
    def configured(self) -> bool:
        return bool(self.merchant_id and self.callback_url)

    def request_payment(
        self, *, amount_irr: int, description: str, payment_id: str, mobile: str = ""
    ) -> PaymentRequestResult:
        if not self.configured:
            raise ProviderError("provider_not_configured", "Zarinpal is not configured")
        callback = f"{self.callback_url}?payment_id={payment_id}"
        payload: dict[str, Any] = {
            "merchant_id": self.merchant_id,
            "amount": amount_irr,
            "callback_url": callback,
            "description": description,
            "metadata": {"mobile": mobile} if mobile else {},
        }
        response = _post_json(self.request_url, payload)
        data = response.get("data") or {}
        authority = str(data.get("authority", ""))
        code = str(data.get("code", ""))
        if not authority or code not in {"100", "101"}:
            errors = response.get("errors") or {}
            raise ProviderError(
                f"zarinpal_request_{errors.get('code', code or 'unknown')}",
                "Zarinpal did not create a payment authority",
            )
        return PaymentRequestResult(
            reference=authority,
            redirect_url=f"{self.gateway_url.rstrip('/')}/{authority}",
            raw_status=code,
        )

    def verify_payment(self, *, amount_irr: int, authority: str) -> PaymentVerifyResult:
        if not self.configured:
            raise ProviderError("provider_not_configured", "Zarinpal is not configured")
        response = _post_json(
            self.verify_url,
            {"merchant_id": self.merchant_id, "amount": amount_irr, "authority": authority},
        )
        data = response.get("data") or {}
        code = str(data.get("code", ""))
        captured = code in {"100", "101"}
        return PaymentVerifyResult(
            captured=captured,
            reference=str(data.get("ref_id", authority)),
            card_hash=str(data.get("card_hash", "")),
            raw_status=code,
        )
