import re

from django.conf import settings
from django.core.management import call_command
from django.test import TestCase
from rest_framework.test import APIClient

from iam.models import Role, RoleAssignment, User
from operations.models import (
    OperationalDrill,
    PlatformParity,
    ReleaseReadiness,
    RequirementEvidence,
    UATExecution,
)


class PhaseTenReadinessTests(TestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        call_command("seed_phase_one", verbosity=0)
        call_command("seed_phase_ten", verbosity=0)

    def test_traceability_has_evidence_and_external_dependencies_are_honest(self) -> None:
        prd = (settings.BASE_DIR.parents[1] / "docs" / "PRD.md").read_text(encoding="utf-8")
        expected = set(
            re.findall(
                r"\b(?:ACC|CAT|SRH|REC|UGC|VIS|CX|OFR|CHK|ORD|PAY|RMA|SRC|AI|DAT|VOC)-\d{3}\b",
                prd,
            )
        )
        recorded = set(
            RequirementEvidence.objects.exclude(
                requirement_code="PRODUCTION_EXTERNALS"
            ).values_list("requirement_code", flat=True)
        )
        self.assertEqual(recorded, expected)
        self.assertEqual(len(recorded), 177)
        verified = RequirementEvidence.objects.filter(status="verified")
        self.assertTrue(verified.exists())
        for item in verified:
            self.assertTrue(item.code_references)
            self.assertTrue(item.api_references)
            self.assertTrue(item.screen_references)
            self.assertTrue(item.test_references)
            self.assertTrue(item.runbook_references)
            for reference in (
                item.code_references
                + item.screen_references
                + item.test_references
                + item.runbook_references
            ):
                self.assertTrue(
                    (settings.BASE_DIR.parents[1] / reference).exists(),
                    f"Traceability reference is missing: {reference}",
                )
        external = RequirementEvidence.objects.get(requirement_code="PRODUCTION_EXTERNALS")
        self.assertEqual(external.status, RequirementEvidence.Status.EXTERNAL)

    def test_uat_evidence_does_not_claim_unexecuted_real_device_work(self) -> None:
        self.assertEqual(UATExecution.objects.filter(status="automated_passed").count(), 14)
        real_device = UATExecution.objects.get(code="UAT-15")
        self.assertEqual(real_device.status, "pending_external")
        self.assertIsNone(real_device.executed_at)
        self.assertFalse(UATExecution.objects.filter(status="synthetic_passed").exists())

    def test_platform_parity_drills_and_release_boundary(self) -> None:
        self.assertFalse(PlatformParity.objects.filter(passed=False).exists())
        self.assertFalse(OperationalDrill.objects.exclude(status="passed").exists())
        release = ReleaseReadiness.objects.get(release_name="arayeshi-1.0-implementation")
        self.assertEqual(release.status, "ready_for_uat")
        self.assertTrue(release.blockers)
        self.assertTrue(release.rollback_plan_hash)

    def test_console_uses_rbac_permission_not_staff_flag(self) -> None:
        unassigned = User.objects.create_user(
            email="phase10-unassigned@example.invalid", password="safe-pass", is_staff=True
        )
        analyst = User.objects.create_user(
            email="phase10-analyst@example.invalid", password="safe-pass"
        )
        RoleAssignment.objects.create(
            user=analyst,
            role=Role.objects.get(code="business_analyst"),
            reason="Synthetic Phase 10 RBAC acceptance",
        )
        client = APIClient()
        client.force_authenticate(unassigned)
        self.assertEqual(client.get("/api/v1/operations/console/dashboard/").status_code, 403)
        client.force_authenticate(analyst)
        self.assertEqual(client.get("/api/v1/operations/console/dashboard/").status_code, 200)
        self.assertEqual(
            client.get("/api/v1/operations/console/queues/support/").status_code,
            403,
        )

        support_agent = User.objects.create_user(
            email="phase10-support@example.invalid", password="safe-pass"
        )
        RoleAssignment.objects.create(
            user=support_agent,
            role=Role.objects.get(code="support_l1"),
            reason="Synthetic Phase 10 least-privilege acceptance",
        )
        client.force_authenticate(support_agent)
        self.assertEqual(
            client.get("/api/v1/operations/console/queues/support/").status_code,
            200,
        )
        self.assertEqual(
            client.get("/api/v1/operations/console/queues/finance/").status_code,
            403,
        )
