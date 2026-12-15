from django.test import TestCase
from django.urls import reverse


class HealthApiTests(TestCase):
    def test_live_endpoint_is_public(self) -> None:
        response = self.client.get(reverse("v1:health-live"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_ready_endpoint_checks_dependencies(self) -> None:
        response = self.client.get(reverse("v1:health-ready"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["dependencies"]["database"], "ok")

    def test_browser_preflight_allows_application_headers(self) -> None:
        response = self.client.options(
            "/api/v1/operations/assistant/ask/",
            HTTP_ORIGIN="http://localhost:3000",
            HTTP_ACCESS_CONTROL_REQUEST_METHOD="POST",
            HTTP_ACCESS_CONTROL_REQUEST_HEADERS=(
                "content-type,x-assistant-session,idempotency-key,x-cart-token"
            ),
        )

        self.assertEqual(response.status_code, 200)
        allowed = response.headers["access-control-allow-headers"].lower()
        self.assertIn("x-assistant-session", allowed)
        self.assertIn("idempotency-key", allowed)
        self.assertIn("x-cart-token", allowed)
