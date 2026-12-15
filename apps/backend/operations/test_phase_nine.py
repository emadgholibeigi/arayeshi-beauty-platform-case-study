from datetime import timedelta

from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone

from iam.models import Consent, ConsentDocument, User
from operations.models import (
    AnalyticsEvent,
    CustomerJourney,
    CustomerSegment,
    DataRetentionPolicy,
    Experiment,
    FeatureFlag,
    GiftValueAccount,
    GiftValueEntry,
    LegalHold,
)
from operations.services import (
    OperationsError,
    add_loyalty_points,
    apply_gift_value,
    approve_governed_export,
    change_feature_flag,
    enroll_customer_journey,
    evaluate_risk,
    experiment_variant,
    record_analytics_event,
    request_governed_export,
    rollback_feature_flag,
    schedule_purge,
    set_marketing_preference,
    snapshot_kpis,
    start_impersonation,
    submit_risk_appeal,
)


class PhaseNineIntelligenceControlsTests(TestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        call_command("seed_phase_one", verbosity=0)
        call_command("seed_phase_nine", verbosity=0)
        cls.user = User.objects.create_user(
            email="phase9-user@example.invalid", password="safe-pass"
        )
        cls.staff = User.objects.create_user(
            email="phase9-admin@example.invalid", password="safe-pass", is_staff=True
        )
        cls.reviewer = User.objects.create_user(
            email="phase9-reviewer@example.invalid", password="safe-pass", is_staff=True
        )

    def test_analytics_consent_redaction_immutability_and_idempotency(self) -> None:
        with self.assertRaises(OperationsError):
            record_analytics_event(
                event_name="view_product",
                occurred_at=timezone.now(),
                surface="android",
                idempotency_key="phase9-no-consent",
            )
        event = record_analytics_event(
            event_name="view_product",
            occurred_at=timezone.now(),
            surface="android",
            idempotency_key="phase9-event",
            session_token="synthetic-session",
            properties={"phone": "09121234567", "safe": "value"},
            consent_scope="analytics",
        )
        replay = record_analytics_event(
            event_name="view_product",
            occurred_at=event.occurred_at,
            surface="android",
            idempotency_key="phase9-event",
            session_token="synthetic-session",
            properties={"phone": "09121234567", "safe": "value"},
            consent_scope="analytics",
        )
        self.assertEqual(event.id, replay.id)
        self.assertNotIn("09121234567", str(event.properties))
        event.surface = "ios"
        with self.assertRaises(ValueError):
            event.save()
        self.assertEqual(AnalyticsEvent.objects.count(), 1)

    def test_loyalty_ledger_risk_explanation_and_kpi_quality(self) -> None:
        earned = add_loyalty_points(
            user=self.user,
            points=100,
            event_type="purchase",
            reference_type="order",
            reference_id="synthetic-order",
            idempotency_key="phase9-loyalty-earn",
        )
        self.assertEqual(earned.balance_after, 100)
        with self.assertRaises(OperationsError):
            add_loyalty_points(
                user=self.user,
                points=-101,
                event_type="redeem",
                reference_type="order",
                reference_id="synthetic-order-2",
                idempotency_key="phase9-loyalty-overdraw",
            )
        case = evaluate_risk(
            domain="payment",
            subject_type="user",
            subject_id=str(self.user.id),
            facts={"velocity": "high"},
        )
        assert case is not None
        self.assertEqual(case.reason_codes, ["payment-velocity"])
        snapshots = snapshot_kpis()
        self.assertTrue(snapshots)
        self.assertTrue(all(item.source_checksum for item in snapshots))

    def test_feature_flag_changes_are_revisioned_and_rollbackable(self) -> None:
        flag = FeatureFlag.objects.get(key="loyalty")
        changed = change_feature_flag(
            flag=flag,
            actor=self.staff,
            enabled=False,
            rules={"markets": []},
            kill_switch=True,
            reason="Synthetic incident drill",
        )
        revision = changed.revisions.get(version=changed.version)
        self.assertFalse(changed.enabled)
        restored = rollback_feature_flag(
            flag=changed,
            revision=revision,
            actor=self.staff,
            reason="Drill complete",
        )
        self.assertTrue(restored.enabled)
        self.assertFalse(restored.kill_switch)
        self.assertGreaterEqual(restored.updated_at, timezone.now() - timedelta(seconds=5))

    def test_crm_requires_consent_channel_preference_and_frequency_control(self) -> None:
        with self.assertRaises(OperationsError):
            set_marketing_preference(
                user=self.user, topic="education", channel="email", enabled=True
            )
        consent = Consent.objects.create(
            user=self.user,
            document=ConsentDocument.objects.filter(purpose="marketing").first(),
            evidence={"acceptance": "phase9-test"},
        )
        preference = set_marketing_preference(
            user=self.user,
            topic="education",
            channel="email",
            enabled=True,
            frequency_cap_per_week=2,
            quiet_hours={"from": "22:00", "to": "08:00"},
        )
        self.assertEqual(preference.consent_reference, str(consent.id))
        segment = CustomerSegment.objects.get(code="consented-education")
        self.assertEqual(segment.consent_scope, "marketing")
        journey = CustomerJourney.objects.get(code="education-onboarding")
        enrollment = enroll_customer_journey(journey=journey, user=self.user)
        self.assertEqual(enrollment.consent_reference, str(consent.id))

    def test_export_impersonation_gift_and_retention_are_governed(self) -> None:
        export = request_governed_export(
            actor=self.staff,
            domain="support",
            reason="Investigate aggregate SLA drift",
            columns=["ticket_number", "status"],
            filters={"phone": "09121234567"},
            row_limit=100,
        )
        self.assertNotIn("09121234567", str(export.filters_redacted))
        with self.assertRaises(OperationsError):
            approve_governed_export(item=export, actor=self.staff)
        export = approve_governed_export(item=export, actor=self.reviewer)
        self.assertEqual(export.status, "approved")
        with self.assertRaises(OperationsError):
            start_impersonation(
                actor=self.staff,
                subject=self.user,
                ticket_reference="TKT-9",
                reason="Troubleshoot",
                mfa_verified=False,
            )
        session = start_impersonation(
            actor=self.staff,
            subject=self.user,
            ticket_reference="TKT-9",
            reason="Troubleshoot an account display issue",
            mfa_verified=True,
        )
        self.assertTrue(session.financial_actions_blocked)
        account = GiftValueAccount.objects.create(
            public_code_hash="phase9-gift-hash", owner=self.user, currency="IRR"
        )
        credit = apply_gift_value(
            account=account,
            amount_minor=10_000,
            event_type="issued",
            reference_type="campaign",
            reference_id="phase9",
        )
        replay = apply_gift_value(
            account=account,
            amount_minor=10_000,
            event_type="issued",
            reference_type="campaign",
            reference_id="phase9",
        )
        self.assertEqual(credit.id, replay.id)
        with self.assertRaisesMessage(ValueError, "immutable"):
            entry = GiftValueEntry.objects.get(pk=credit.id)
            entry.amount_minor = 1
            entry.save()
        policy = DataRetentionPolicy.objects.create(
            code="phase9-feedback",
            data_class="feedback",
            purpose="product improvement",
            retention_days=395,
            legal_basis="legitimate_interest",
            disposal_method="hard_delete",
        )
        LegalHold.objects.create(
            public_number="HOLD-PHASE9",
            subject_type="user",
            subject_id=str(self.user.id),
            reason_encrypted="fixture-encrypted",
            starts_at=timezone.now(),
            created_by=self.staff,
        )
        with self.assertRaises(OperationsError):
            schedule_purge(policy=policy, subject_type="user", subject_id=str(self.user.id))

    def test_experiment_is_deterministic_and_risk_has_appeal_path(self) -> None:
        experiment = Experiment.objects.create(
            code="phase9-checkout-copy",
            hypothesis="Clearer copy reduces abandonment",
            variants=["control", "clear"],
            allocation_percent=100,
            primary_metric="checkout_completion",
            guardrail_metrics=["refund_rate"],
            status="running",
            starts_at=timezone.now() - timedelta(minutes=1),
            ends_at=timezone.now() + timedelta(days=1),
        )
        first = experiment_variant(experiment=experiment, subject_key=str(self.user.id))
        second = experiment_variant(experiment=experiment, subject_key=str(self.user.id))
        self.assertEqual(first, second)
        self.assertIn(first, ("control", "clear"))
        case = evaluate_risk(
            domain="payment",
            subject_type="user",
            subject_id=str(self.user.id),
            facts={"velocity": "high"},
        )
        assert case is not None
        appeal = submit_risk_appeal(
            case=case,
            user=self.user,
            statement="This was legitimate account activity",
            evidence=[{"phone": "09121234567", "reference": "safe"}],
        )
        self.assertNotIn("09121234567", str(appeal.evidence_redacted))
