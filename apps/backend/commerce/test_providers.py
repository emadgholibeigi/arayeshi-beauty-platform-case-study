from __future__ import annotations

import json
from unittest.mock import MagicMock, patch

from django.test import SimpleTestCase, override_settings

from commerce.payment_providers import ProviderError, ZarinpalProvider
from notifications.providers import DeliveryRequest, KavenegarProvider


def response_with(payload: dict) -> MagicMock:  # type: ignore[type-arg]
    context = MagicMock()
    context.__enter__.return_value.read.return_value = json.dumps(payload).encode()
    return context


@override_settings(
    ZARINPAL_MERCHANT_ID="sandbox-merchant",
    ZARINPAL_CALLBACK_URL="https://example.invalid/callback",
)
class ZarinpalProviderTests(SimpleTestCase):
    @patch("commerce.payment_providers.urllib.request.urlopen")
    def test_request_and_verify_use_server_amount(self, urlopen: MagicMock) -> None:
        urlopen.side_effect = [
            response_with({"data": {"code": 100, "authority": "A0000001"}}),
            response_with(
                {"data": {"code": 100, "ref_id": 12345, "card_hash": "safe-hash"}}
            ),
        ]
        provider = ZarinpalProvider()
        request_result = provider.request_payment(
            amount_irr=12_345_678,
            description="test order",
            payment_id="payment-1",
        )
        verify_result = provider.verify_payment(
            amount_irr=12_345_678, authority=request_result.reference
        )
        request_payload = json.loads(urlopen.call_args_list[0].args[0].data)
        verify_payload = json.loads(urlopen.call_args_list[1].args[0].data)
        self.assertEqual(request_payload["amount"], 12_345_678)
        self.assertEqual(verify_payload["amount"], 12_345_678)
        self.assertTrue(verify_result.captured)
        self.assertEqual(verify_result.reference, "12345")

    @override_settings(ZARINPAL_MERCHANT_ID="")
    def test_unconfigured_provider_fails_closed(self) -> None:
        with self.assertRaises(ProviderError):
            ZarinpalProvider().request_payment(
                amount_irr=1, description="x", payment_id="payment-1"
            )


@override_settings(KAVENEGAR_API_KEY="sandbox-key", KAVENEGAR_SENDER="100000")
class KavenegarProviderTests(SimpleTestCase):
    @patch("notifications.providers.urllib.request.urlopen")
    def test_retry_uses_stable_local_id(self, urlopen: MagicMock) -> None:
        payload = {"return": {"status": 200}, "entries": [{"messageid": 42}]}
        urlopen.side_effect = [response_with(payload), response_with(payload)]
        request = DeliveryRequest(
            channel="sms",
            destination="09000000000",
            subject="",
            body="test",
            idempotency_key="notification-event-1",
        )
        provider = KavenegarProvider()
        self.assertEqual(provider.send(request), "42")
        self.assertEqual(provider.send(request), "42")
        first_url = urlopen.call_args_list[0].args[0]
        second_url = urlopen.call_args_list[1].args[0]
        self.assertEqual(first_url, second_url)
