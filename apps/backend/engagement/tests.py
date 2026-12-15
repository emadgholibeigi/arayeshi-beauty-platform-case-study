from decimal import Decimal

from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from catalog.models import SKU, Brand, CatalogRevision, Category, Product, Source
from iam.models import Consent, ConsentDocument, Role, RoleAssignment, User
from operations.models import SafetyCase

from .models import (
    CareReminder,
    FeedbackCase,
    ModerationDecision,
    ProductAnswer,
    Review,
    VisualCalibration,
    VisualSession,
)
from .services import (
    EngagementError,
    add_visual_match,
    create_care_reminder,
    create_visual_session,
    delete_visual_session,
    log_product_experience,
    moderate_review,
    submit_answer,
    submit_feedback,
    submit_question,
    submit_review,
    vote_review,
)


class EngagementAcceptanceTests(TestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        call_command("seed_phase_one", verbosity=0)
        cls.user = User.objects.create_user(email="engagement-user@example.invalid")
        cls.other = User.objects.create_user(email="engagement-other@example.invalid")
        cls.moderator = User.objects.create_user(
            email="engagement-moderator@example.invalid", is_staff=True
        )
        RoleAssignment.objects.create(
            user=cls.moderator,
            role=Role.objects.get(code="support_l1"),
            reason="UGC moderation acceptance",
        )
        source = Source.objects.create(
            code="engagement-synthetic",
            name="Engagement synthetic source",
            kind=Source.Kind.DEMO,
            publisher="Acceptance test",
            base_url="https://example.invalid",
            license_code="synthetic-only",
            usage_scope=["test"],
            markets=["ZZ"],
            locales=["fa"],
            redistribution_allowed=False,
            attribution_required=False,
            status=Source.Status.ACTIVE,
        )
        category = Category.objects.create(
            code="engagement-test",
            slug="engagement-test",
            name_fa="آزمایش تعامل",
            name_en="Engagement test",
            path="/engagement-test/",
            source=source,
        )
        brand = Brand.objects.create(
            canonical_name="Synthetic Engagement Brand",
            slug="synthetic-engagement-brand",
            status=Brand.Status.ACTIVE,
            source=source,
            source_external_id="engagement-brand",
            is_demo=True,
        )
        cls.product = Product.objects.create(
            brand=brand,
            category=category,
            canonical_name="Synthetic Engagement Product",
            slug="synthetic-engagement-product",
            source_checked_at=timezone.now(),
            owner=cls.moderator,
            is_demo=True,
        )
        revision = CatalogRevision.objects.create(
            entity_type=CatalogRevision.EntityType.PRODUCT,
            entity_id=cls.product.id,
            revision_number=1,
            state=CatalogRevision.State.PUBLISHED,
            data={"name": cls.product.canonical_name},
            change_summary="Synthetic engagement fixture",
            content_hash="a" * 64,
            completeness_score=100,
            created_by=cls.moderator,
            reviewed_by=cls.moderator,
            published_by=cls.moderator,
            published_at=timezone.now(),
        )
        cls.product.published_revision = revision
        cls.product.save(update_fields=("published_revision",))
        cls.sku = SKU.objects.create(
            product=cls.product,
            code="ENG-001",
            name="Synthetic shade",
            gtin="",
            market="ZZ",
            source=source,
            published_revision=revision,
        )
        cls.personalization_consent = Consent.objects.create(
            user=cls.user,
            document=ConsentDocument.objects.get(purpose="personalization"),
        )
        cls.visual_consent = Consent.objects.create(
            user=cls.user,
            document=ConsentDocument.objects.get(purpose="visual_processing"),
        )
        cls.beauty_consent = Consent.objects.create(
            user=cls.user,
            document=ConsentDocument.objects.get(purpose="beauty_profile"),
        )

    def test_review_is_redacted_moderated_immutable_and_vote_is_unique(self) -> None:
        review = submit_review(
            user=self.user,
            product=self.product,
            sku=self.sku,
            order_line=None,
            rating=4,
            dimensions={"texture": 5},
            body="محصول خوب است تماس 09121234567",
            usage_days=10,
            self_reported_context={"skin_type": "dry"},
        )
        self.assertIn("[حذف اطلاعات تماس]", review.body)
        self.assertIn("pii", review.moderation_labels)
        self.assertEqual(review.status, Review.Status.PENDING)
        review = moderate_review(
            review=review,
            actor=self.moderator,
            action="publish",
            reason_codes=["pii_redacted"],
            note="اطلاعات تماس حذف شد",
        )
        self.assertEqual(review.status, Review.Status.PUBLISHED)
        vote_review(review=review, user=self.other, helpful=True, fingerprint="device-one")
        vote_review(review=review, user=self.other, helpful=False, fingerprint="device-one")
        review.refresh_from_db()
        self.assertEqual(review.helpful_count, 0)
        decision = ModerationDecision.objects.filter(review=review).latest("created_at")
        decision.action = "tampered"
        with self.assertRaisesMessage(ValueError, "immutable"):
            decision.save()

    def test_review_author_cannot_self_moderate_or_self_vote(self) -> None:
        review = submit_review(
            user=self.user,
            product=self.product,
            sku=self.sku,
            order_line=None,
            rating=5,
            dimensions={},
            body="نظر مستقل و کافی",
            usage_days=3,
            self_reported_context={},
        )
        with self.assertRaisesMessage(EngagementError, "Author cannot"):
            moderate_review(
                review=review,
                actor=self.user,
                action="publish",
                reason_codes=["ok"],
                note="self",
            )
        review.status = Review.Status.PUBLISHED
        review.save(update_fields=("status",))
        with self.assertRaisesMessage(EngagementError, "authors cannot vote"):
            vote_review(review=review, user=self.user, helpful=True)

    def test_question_identity_labels_require_verified_role(self) -> None:
        question = submit_question(product=self.product, user=self.user, body="روش استفاده چیست؟")
        with self.assertRaisesMessage(EngagementError, "Expert identity"):
            submit_answer(
                question=question,
                user=self.user,
                identity_label=ProductAnswer.Identity.EXPERT,
                body="پاسخ",
            )
        answer = submit_answer(
            question=question,
            user=self.moderator,
            identity_label=ProductAnswer.Identity.EXPERT,
            body="طبق راهنمای رسمی استفاده شود",
            citations=[{"source": "official"}],
        )
        self.assertEqual(answer.identity_label, ProductAnswer.Identity.EXPERT)

    def test_visual_processing_requires_purpose_consent_and_calibration(self) -> None:
        with self.assertRaisesMessage(EngagementError, "Active consent"):
            create_visual_session(
                user=self.user,
                mode="try_on",
                processing_mode=VisualSession.ProcessingMode.CLOUD,
            )
        with self.assertRaisesMessage(EngagementError, "does not cover"):
            create_visual_session(
                user=self.user,
                mode="try_on",
                processing_mode=VisualSession.ProcessingMode.CLOUD,
                consent_id=self.personalization_consent.id,
            )
        session = create_visual_session(
            user=self.user,
            mode="try_on",
            processing_mode=VisualSession.ProcessingMode.CLOUD,
            consent_id=self.visual_consent.id,
            retain_asset=True,
        )
        self.assertFalse(session.beautification_enabled)
        with self.assertRaisesMessage(EngagementError, "calibrated asset"):
            add_visual_match(
                session=session,
                sku=self.sku,
                confidence=Decimal("0.9000"),
                evidence={},
            )
        VisualCalibration.objects.create(
            sku=self.sku,
            mode=VisualCalibration.Mode.TRY_ON,
            calibration={"lab": [50, 20, 10]},
            source_reference="synthetic-calibration",
            license_reference="synthetic-only",
            bias_evaluation={"fixture": True},
            status="validated",
            validated_at=timezone.now(),
        )
        options = APIClient().get(
            f"/api/v1/engagement/products/{self.product.slug}/visual-options/"
        )
        self.assertEqual(options.status_code, 200, options.content)
        self.assertEqual(len(options.json()["results"]), 1)
        self.assertEqual(options.json()["processing_default"], "on_device")
        self.assertFalse(options.json()["beautification_enabled"])
        match = add_visual_match(
            session=session,
            sku=self.sku,
            confidence=Decimal("0.9000"),
            evidence={"on_device": True},
        )
        self.assertIn("تخمینی", match.disclaimer)
        delete_visual_session(session=session, user=self.user)
        session.refresh_from_db()
        self.assertFalse(session.raw_asset_retained)
        self.assertIsNotNone(session.deleted_at)

    def test_care_requires_correct_consent_and_adverse_event_opens_safety_case(self) -> None:
        with self.assertRaisesMessage(EngagementError, "does not cover"):
            create_care_reminder(
                user=self.user,
                consent_id=self.visual_consent.id,
                kind="morning",
                schedule={"hour": 8},
                channel="in_app",
            )
        reminder = create_care_reminder(
            user=self.user,
            consent_id=self.personalization_consent.id,
            kind="morning",
            schedule={"hour": 8},
            channel="in_app",
        )
        self.assertTrue(CareReminder.objects.filter(pk=reminder.pk, active=True).exists())
        experience = log_product_experience(
            user=self.user,
            sku=self.sku,
            consent_id=self.beauty_consent.id,
            kind="adverse_reaction",
            severity="critical",
            notes="تورم شدید پس از مصرف",
        )
        self.assertIsNotNone(experience.safety_case_id)
        self.assertTrue(SafetyCase.objects.filter(pk=experience.safety_case_id).exists())

    def test_feedback_deduplicates_without_exposing_raw_text(self) -> None:
        first = submit_feedback(
            user=self.user,
            source="in_product",
            category="accessibility",
            body="دکمه خرید با صفحه خوان پیدا نمی‌شود 09121234567",
            severity="high",
        )
        second = submit_feedback(
            user=self.other,
            source="support",
            category="accessibility",
            body="دکمه خرید با صفحه خوان پیدا نمی‌شود 09121234567",
            severity="high",
        )
        self.assertIn("[حذف اطلاعات تماس]", first.body_redacted)
        self.assertEqual(second.duplicate_of_id, first.id)
        first.refresh_from_db()
        self.assertEqual(first.frequency, 2)

    def test_public_and_console_api_enforce_visibility_and_rbac(self) -> None:
        review = submit_review(
            user=self.user,
            product=self.product,
            sku=self.sku,
            order_line=None,
            rating=4,
            dimensions={},
            body="برای انتشار آماده است",
            usage_days=5,
            self_reported_context={},
        )
        client = APIClient()
        public = client.get(f"/api/v1/engagement/products/{self.product.slug}/reviews/")
        self.assertEqual(public.status_code, 200)
        self.assertEqual(public.json()["results"], [])

        client.force_authenticate(self.other)
        self.assertEqual(client.get("/api/v1/engagement/console/ugc/").status_code, 403)
        client.force_authenticate(self.moderator)
        queue = client.get("/api/v1/engagement/console/ugc/")
        self.assertEqual(queue.status_code, 200)
        self.assertEqual(queue.json()["results"][0]["id"], str(review.id))

        response = client.post(
            f"/api/v1/engagement/console/ugc/{review.id}/moderate/",
            {"action": "publish", "reason_codes": ["clean"], "note": "بازبینی شد"},
            format="json",
        )
        self.assertEqual(response.status_code, 200, response.content)
        public = APIClient().get(f"/api/v1/engagement/products/{self.product.slug}/reviews/")
        self.assertEqual(len(public.json()["results"]), 1)

    def test_feedback_api_accepts_anonymous_without_user_identity(self) -> None:
        response = APIClient().post(
            "/api/v1/engagement/feedback/",
            {
                "source": "in_product",
                "category": "navigation",
                "body": "پیدا کردن دسته سخت است",
                "severity": "normal",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201, response.content)
        item = FeedbackCase.objects.get(public_number=response.json()["public_number"])
        self.assertIsNone(item.user_id)

    def test_review_summary_requires_five_published_source_reviews(self) -> None:
        client = APIClient()
        endpoint = f"/api/v1/engagement/products/{self.product.slug}/reviews/"
        self.assertIsNone(client.get(endpoint).json()["summary"])
        for number in range(5):
            author = User.objects.create_user(email=f"summary-{number}@example.invalid")
            review = submit_review(
                user=author,
                product=self.product,
                sku=self.sku,
                order_line=None,
                rating=number % 2 + 4,
                dimensions={"texture": 4},
                body=f"تجربه مستقل شماره {number}",
                usage_days=7,
                self_reported_context={},
            )
            moderate_review(
                review=review,
                actor=self.moderator,
                action="publish",
                reason_codes=["clean"],
                note="summary acceptance",
            )
        payload = client.get(endpoint).json()
        self.assertEqual(payload["summary"]["review_count"], 5)
        self.assertEqual(len(payload["summary"]["source_review_ids"]), 5)
        self.assertIn("ادعای رسمی", payload["summary"]["limitations"])
