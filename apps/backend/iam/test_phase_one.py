from __future__ import annotations

import pyotp
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from core.models import AuditEvent, OutboxEvent, SecurityEvent
from core.services import audit
from notifications.models import NotificationDelivery
from notifications.services import dispatch_pending

from .models import (
    Address,
    BeautyProfile,
    ConsentDocument,
    Identity,
    OtpChallenge,
    Role,
    RoleAssignment,
    Session,
    User,
)
from .policies import evaluate_access


@override_settings(DEBUG=True, OTP_SANDBOX_CODE="123456")
class PhaseOneIdentityApiTests(TestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        call_command("seed_phase_one", verbosity=0)

    def setUp(self) -> None:
        cache.clear()
        self.client = APIClient()

    @staticmethod
    def device() -> dict[str, str]:
        return {
            "fingerprint": "test-browser-fingerprint",
            "name": "Test browser",
            "platform": "web",
            "app_version": "phase-1-test",
        }

    def request_code(self, identifier: str, purpose: str = "login") -> str:
        response = self.client.post(
            reverse("otp-request"),
            {"identifier": identifier, "purpose": purpose},
            format="json",
        )
        self.assertEqual(response.status_code, 202)
        return str(response.json()["challenge_id"])

    def login(self, identifier: str, *, client_type: str = "mobile") -> dict[str, object]:
        challenge_id = self.request_code(identifier)
        response = self.client.post(
            reverse("otp-verify"),
            {
                "challenge_id": challenge_id,
                "code": "123456",
                "device": self.device(),
                "client_type": client_type,
            },
            format="json",
        )
        self.assertEqual(response.status_code, 200, response.content)
        return response.json()

    def authorize(self, token: str) -> None:
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

    def test_otp_is_enumeration_safe_and_identity_is_encrypted(self) -> None:
        first = self.client.post(
            reverse("otp-request"),
            {"identifier": "not-an-identity", "purpose": "login"},
            format="json",
        )
        second = self.client.post(
            reverse("otp-request"),
            {"identifier": "person@example.com", "purpose": "login"},
            format="json",
        )
        self.assertEqual(first.status_code, second.status_code)
        self.assertEqual(set(first.json()), set(second.json()))
        payload = self.client.post(
            reverse("otp-verify"),
            {
                "challenge_id": second.json()["challenge_id"],
                "code": "123456",
                "device": self.device(),
                "client_type": "mobile",
            },
            format="json",
        ).json()
        user = User.objects.get()
        self.assertNotIn("person@example.com", user.email or "")
        self.assertEqual(user.identities.get().reveal(), "person@example.com")
        self.authorize(str(payload["access_token"]))
        self.assertEqual(self.client.get(reverse("me")).status_code, 200)
        self.assertTrue(user.role_assignments.filter(role__code="customer").exists())

    def test_failed_otp_attempts_and_lock_survive_error_response(self) -> None:
        challenge_id = self.request_code("locked@example.com")
        for _ in range(5):
            response = self.client.post(
                reverse("otp-verify"),
                {
                    "challenge_id": challenge_id,
                    "code": "000000",
                    "device": self.device(),
                    "client_type": "mobile",
                },
                format="json",
            )
            self.assertEqual(response.status_code, 401)
        challenge = OtpChallenge.objects.get(pk=challenge_id)
        self.assertEqual(challenge.attempts, 5)
        self.assertEqual(challenge.status, OtpChallenge.Status.LOCKED)
        self.assertEqual(
            SecurityEvent.objects.filter(event_type="otp.verification_failed").count(), 5
        )

    def test_refresh_rotation_reuse_revokes_family(self) -> None:
        payload = self.login("rotation@example.com")
        old_refresh = str(payload["refresh_token"])
        rotated = self.client.post(
            reverse("auth-refresh"),
            {"refresh_token": old_refresh, "client_type": "mobile"},
            format="json",
        )
        self.assertEqual(rotated.status_code, 200)
        reused = self.client.post(
            reverse("auth-refresh"),
            {"refresh_token": old_refresh, "client_type": "mobile"},
            format="json",
        )
        self.assertEqual(reused.status_code, 401)
        session = Session.objects.get(pk=payload["session_id"])
        self.assertEqual(session.revoke_reason, "refresh_reuse_detected")

    def test_cookie_session_enforces_csrf(self) -> None:
        strict_client = APIClient(enforce_csrf_checks=True)
        request_response = strict_client.post(
            reverse("otp-request"),
            {"identifier": "cookie@example.com", "purpose": "login"},
            format="json",
        )
        login_response = strict_client.post(
            reverse("otp-verify"),
            {
                "challenge_id": request_response.json()["challenge_id"],
                "code": "123456",
                "device": self.device(),
                "client_type": "web",
            },
            format="json",
        )
        self.assertTrue(login_response.json()["cookie_session"])
        denied = strict_client.patch(reverse("me"), {"display_name": "No CSRF"}, format="json")
        self.assertEqual(denied.status_code, 403)
        csrf = strict_client.cookies["csrftoken"].value
        allowed = strict_client.patch(
            reverse("me"),
            {"display_name": "CSRF protected"},
            format="json",
            HTTP_X_CSRFTOKEN=csrf,
        )
        self.assertEqual(allowed.status_code, 200)

    def test_required_mfa_enrollment_and_one_time_recovery_code(self) -> None:
        user = User.objects.create_user(email="operator@example.com")
        RoleAssignment.objects.create(
            user=user,
            role=Role.objects.get(code="support_l1"),
            reason="phase one test",
        )
        first = self.login("operator@example.com")
        self.assertTrue(first["mfa_required"])
        self.assertTrue(first["mfa_enrollment_required"])
        enrollment = self.client.post(
            reverse("mfa-enroll"),
            {"preauth_token": first["preauth_token"]},
            format="json",
        )
        self.assertEqual(enrollment.status_code, 201)
        code = pyotp.TOTP(enrollment.json()["secret"]).now()
        verified = self.client.post(
            reverse("mfa-verify"),
            {
                "preauth_token": first["preauth_token"],
                "method_id": enrollment.json()["method_id"],
                "code": code,
                "client_type": "mobile",
            },
            format="json",
        )
        self.assertEqual(verified.status_code, 200)
        recovery = verified.json()["recovery_codes"][0]
        second = self.login("operator@example.com")
        recovered = self.client.post(
            reverse("mfa-verify"),
            {
                "preauth_token": second["preauth_token"],
                "code": recovery,
                "client_type": "mobile",
            },
            format="json",
        )
        self.assertEqual(recovered.status_code, 200)
        third = self.login("operator@example.com")
        replay = self.client.post(
            reverse("mfa-verify"),
            {
                "preauth_token": third["preauth_token"],
                "code": recovery,
                "client_type": "mobile",
            },
            format="json",
        )
        self.assertEqual(replay.status_code, 401)

    def test_scope_policy_and_immediate_assignment_revocation(self) -> None:
        user = User.objects.create_user(email="seller-operator@example.com")
        assignment = RoleAssignment.objects.create(
            user=user,
            role=Role.objects.get(code="seller_order_operator"),
            scope_type="seller",
            scope_id="seller-a",
            reason="assigned order queue",
        )
        self.assertTrue(
            evaluate_access(
                user=user,
                resource="order",
                action="read",
                attributes={"seller": "seller-a"},
            ).allowed
        )
        self.assertFalse(
            evaluate_access(
                user=user,
                resource="order",
                action="read",
                attributes={"seller": "seller-b"},
            ).allowed
        )
        assignment.suspended_at = timezone.now()
        assignment.save(update_fields=("suspended_at",))
        self.assertFalse(
            evaluate_access(
                user=user,
                resource="order",
                action="read",
                attributes={"seller": "seller-a"},
            ).allowed
        )

    def test_consent_idempotency_beauty_profile_and_withdrawal(self) -> None:
        payload = self.login("consent@example.com")
        self.authorize(str(payload["access_token"]))
        document = ConsentDocument.objects.get(purpose="beauty_profile")
        request_payload = {"document_id": document.id}
        first = self.client.post(
            reverse("consent-grant"),
            request_payload,
            format="json",
            HTTP_IDEMPOTENCY_KEY="beauty-consent-1",
        )
        second = self.client.post(
            reverse("consent-grant"),
            request_payload,
            format="json",
            HTTP_IDEMPOTENCY_KEY="beauty-consent-1",
        )
        self.assertEqual(first.status_code, 200)
        self.assertEqual(second["Idempotency-Replayed"], "true")
        profile = self.client.put(
            reverse("beauty-profile"),
            {
                "consent_id": first.json()["id"],
                "self_reported_data": {
                    "skin_type": "dry",
                    "sensitivities": ["fragrance"],
                },
            },
            format="json",
        )
        self.assertEqual(profile.status_code, 200)
        withdrawn = self.client.post(
            reverse("consent-withdraw"),
            request_payload,
            format="json",
        )
        self.assertEqual(withdrawn.status_code, 200)
        self.assertFalse(BeautyProfile.objects.exists())

    def test_address_fields_are_encrypted_and_owner_projected(self) -> None:
        payload = self.login("address@example.com")
        self.authorize(str(payload["access_token"]))
        created = self.client.post(
            reverse("address-list"),
            {
                "label": "خانه",
                "recipient": "آزمایش کاربر",
                "phone": "+989121234567",
                "line": "تهران، خیابان نمونه",
                "postal_code": "1234567890",
                "country_code": "IR",
                "region_code": "THR",
                "city": "Tehran",
                "is_default": True,
            },
            format="json",
        )
        self.assertEqual(created.status_code, 201, created.content)
        address = Address.objects.get()
        self.assertNotIn("خیابان نمونه", address.line_encrypted)
        self.assertEqual(created.json()["private"]["postal_code"], "1234567890")

    def test_account_merge_requires_both_proofs_and_revokes_source(self) -> None:
        User.objects.create_user(email="duplicate@example.com")
        target_payload = self.login("canonical@example.com")
        self.authorize(str(target_payload["access_token"]))
        requested = self.client.post(
            reverse("account-merge-request"),
            {"identifier": "duplicate@example.com"},
            format="json",
        )
        self.assertEqual(requested.status_code, 202)
        merged = self.client.post(
            reverse("account-merge-verify"),
            {
                "merge_id": requested.json()["merge_id"],
                "challenge_id": requested.json()["challenge_id"],
                "code": "123456",
            },
            format="json",
        )
        self.assertEqual(merged.status_code, 200, merged.content)
        duplicate_identity = Identity.objects.get(
            value_hash=Identity.lookup_hash(Identity.Kind.EMAIL, "duplicate@example.com")
        )
        self.assertEqual(str(duplicate_identity.user_id), str(merged.json()["user_id"]))
        self.assertFalse(User.objects.get(email__isnull=False, status="deleted").is_active)

    def test_upload_is_quarantined_by_signature_and_owner(self) -> None:
        payload = self.login("upload@example.com")
        self.authorize(str(payload["access_token"]))
        image = SimpleUploadedFile(
            "avatar.png",
            b"\x89PNG\r\n\x1a\n" + b"safe-test-content",
            content_type="image/png",
        )
        response = self.client.post(
            reverse("upload-list"),
            {"purpose": "avatar", "file": image},
            format="multipart",
        )
        self.assertEqual(response.status_code, 201, response.content)
        self.assertEqual(response.json()["status"], "quarantined")

    def test_audit_is_immutable_and_redacts_secrets(self) -> None:
        user = User.objects.create_user(email="audit-owner@example.com")
        event = audit(
            actor=user,
            action="test.audit",
            resource_type="test",
            metadata={"email": "audit-owner@example.com", "nested": {"token": "secret"}},
        )
        self.assertEqual(event.metadata["email"], "[REDACTED]")
        self.assertEqual(event.metadata["nested"]["token"], "[REDACTED]")
        event.reason = "mutated"
        with self.assertRaisesMessage(ValueError, "immutable"):
            event.save()
        with self.assertRaisesMessage(ValueError, "cannot be deleted"):
            AuditEvent.objects.get(pk=event.id).delete()

    def test_seed_command_is_repeatable_and_complete(self) -> None:
        call_command("seed_phase_one", verbosity=0)
        call_command("seed_phase_one", check=True, verbosity=0)
        self.assertEqual(Role.objects.count(), 25)

    def test_otp_notification_uses_encrypted_outbox_envelope(self) -> None:
        self.request_code("delivery@example.com")
        event = OutboxEvent.objects.get(event_type="identity.otp_requested")
        serialized = str(event.payload)
        self.assertNotIn("delivery@example.com", serialized)
        self.assertNotIn("123456", serialized)
        self.assertIn("delivery_envelope", event.payload)
        self.assertEqual(dispatch_pending(limit=10), {"sent": 1, "failed": 0})
        event.refresh_from_db()
        self.assertEqual(event.status, OutboxEvent.Status.PUBLISHED)
        self.assertNotIn("delivery_envelope", event.payload)
        self.assertEqual(NotificationDelivery.objects.get().status, "sent")
