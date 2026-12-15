from datetime import timedelta

from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone

from iam.models import User
from operations.models import KnowledgeArticle
from operations.services import (
    OperationsError,
    add_support_message,
    cancel_consultation,
    create_sourcing_request,
    create_support_ticket,
    publish_knowledge_article,
    reschedule_consultation,
    schedule_consultation,
    transition_sourcing,
    transition_support_ticket,
)


class PhaseSevenSourcingSupportTests(TestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        call_command("seed_phase_one", verbosity=0)
        call_command("seed_phase_seven", verbosity=0)
        cls.customer = User.objects.create_user(
            email="phase7-customer@example.invalid", password="safe-pass"
        )
        cls.staff = User.objects.create_user(
            email="phase7-agent@example.invalid", password="safe-pass", is_staff=True
        )

    def test_duplicate_requests_follow_canonical_and_publish_status(self) -> None:
        payload = {
            "request_type": "product",
            "name": "Rare Synthetic Lipstick",
            "brand_name": "Synthetic Brand",
            "market": "IR",
            "visibility": "public",
            "details": {"shade": "rose"},
        }
        canonical = create_sourcing_request(user=self.customer, payload=payload)
        duplicate = create_sourcing_request(user=self.customer, payload=payload)
        canonical.refresh_from_db()
        self.assertEqual(duplicate.status, "duplicate")
        self.assertEqual(duplicate.duplicate_of_id, canonical.id)
        self.assertEqual(canonical.vote_count, 2)
        transitioned = transition_sourcing(
            request=canonical,
            actor=self.staff,
            to_state="sourcing",
            public_note="در حال بررسی تأمین",
            internal_note="confidential supplier note",
            reason_code="triaged",
        )
        self.assertEqual(transitioned.status, "sourcing")
        self.assertNotIn("confidential", transitioned.transitions.last().public_note)

    def test_support_sla_redaction_and_channel_idempotency(self) -> None:
        ticket = create_support_ticket(
            user=self.customer,
            category="payment",
            severity="high",
            subject="Payment follow-up",
            message="Email me at buyer@example.invalid or 09121234567",
            channel="telegram",
        )
        first = ticket.messages.get()
        self.assertIn("[REDACTED_EMAIL]", first.body_redacted)
        self.assertIn("[REDACTED_PHONE]", first.body_redacted)
        response = add_support_message(
            ticket=ticket,
            actor=self.staff,
            body="Public response",
            kind="public",
            channel="email",
            external_message_id="phase7-external-1",
        )
        replay = add_support_message(
            ticket=ticket,
            actor=self.staff,
            body="Public response",
            kind="public",
            channel="email",
            external_message_id="phase7-external-1",
        )
        self.assertEqual(response.id, replay.id)
        ticket.refresh_from_db()
        self.assertIsNotNone(ticket.first_responded_at)

    def test_support_state_machine_pauses_sla_and_records_escalation(self) -> None:
        ticket = create_support_ticket(
            user=self.customer,
            category="payment",
            severity="high",
            subject="SLA state test",
            message="Initial message",
        )
        ticket = transition_support_ticket(
            ticket=ticket,
            actor=self.staff,
            to_state="open",
            reason_code="claimed",
        )
        original_due = ticket.resolution_due_at
        ticket = transition_support_ticket(
            ticket=ticket,
            actor=self.staff,
            to_state="pending_customer",
            reason_code="awaiting_customer",
            public_note="لطفاً اطلاعات تکمیلی ارسال کنید",
        )
        ticket.sla_paused_at = timezone.now() - timedelta(minutes=5)
        ticket.save(update_fields=("sla_paused_at",))
        ticket = transition_support_ticket(
            ticket=ticket,
            actor=self.staff,
            to_state="open",
            reason_code="customer_replied",
        )
        self.assertGreaterEqual(ticket.sla_paused_seconds, 299)
        self.assertGreater(ticket.resolution_due_at, original_due)
        ticket = transition_support_ticket(
            ticket=ticket,
            actor=self.staff,
            to_state="escalated",
            reason_code="complex_case",
        )
        self.assertEqual(ticket.escalation_level, 1)
        self.assertEqual(ticket.events.count(), 4)

    def test_knowledge_requires_independent_reviewer_and_citations(self) -> None:
        owner = self.staff
        article = KnowledgeArticle.objects.create(
            slug="phase7-peer-review",
            title="Synthetic peer review",
            audience="customer",
            locale="fa",
            body="Reviewed content",
            citations=[],
            owner=owner,
            review_due_at=canonical_due_at(),
        )
        with self.assertRaises(OperationsError):
            publish_knowledge_article(article=article, reviewer=owner)
        reviewer = User.objects.create_user(
            email="phase7-reviewer@example.invalid", password="safe-pass", is_staff=True
        )
        with self.assertRaises(OperationsError):
            publish_knowledge_article(article=article, reviewer=reviewer)

    def test_consultation_requires_consent_and_qualified_capacity(self) -> None:
        starts_at = timezone.now() + timedelta(days=1)
        consultation = schedule_consultation(
            user=self.customer,
            specialty="skin_care",
            channel="chat",
            starts_at=starts_at,
            consent_reference="phase7-consent-v1",
        )
        self.assertEqual(consultation.status, "scheduled")
        self.assertEqual(consultation.ends_at, starts_at + timedelta(minutes=30))
        moved = reschedule_consultation(
            consultation=consultation,
            user=self.customer,
            starts_at=starts_at + timedelta(days=1),
        )
        self.assertEqual(moved.rescheduled_from, starts_at)
        cancelled = cancel_consultation(
            consultation=moved,
            user=self.customer,
            reason="برنامه زمانی تغییر کرد",
        )
        self.assertEqual(cancelled.status, "cancelled")
        self.assertIsNotNone(cancelled.cancelled_at)
        with self.assertRaises(OperationsError):
            schedule_consultation(
                user=self.customer,
                specialty="skin_care",
                channel="chat",
                starts_at=starts_at,
                consent_reference="",
            )


def canonical_due_at():
    return timezone.now() + timedelta(days=30)
