from __future__ import annotations

from unittest.mock import patch

from django.core.management import call_command
from django.db.models import F
from django.test import TestCase, override_settings
from django.utils import timezone

from commerce.extensions import (
    installment_quotes,
    save_for_later,
    saved_for_later_payload,
)
from commerce.models import InstallmentPlan, InstallmentProvider, PaymentProviderConfig
from iam.models import User
from marketplace.models import Offer, StockItem
from operations.ai_gateway import complete
from operations.extensions import ExtensionError, recommendation_feed, record_behavior
from operations.models import (
    AIModelAlias,
    AIProviderProfile,
    BehaviorEvent,
    StoreFeatureSetting,
)


class CompletionFoundationTests(TestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        call_command("seed_phase_one", verbosity=0)
        call_command("seed_phase_two", with_demo=True, verbosity=0)
        call_command("seed_phase_four", with_demo=True, verbosity=0)
        call_command("seed_completion", verbosity=0)
        cls.user = User.objects.create_user(email="completion@example.invalid", password="not-used")

    def test_seed_is_repeatable_and_external_features_are_safe_by_default(self) -> None:
        call_command("seed_completion", verbosity=0)
        self.assertTrue(PaymentProviderConfig.objects.get(code="sandbox").enabled)
        self.assertFalse(PaymentProviderConfig.objects.get(code="zarinpal").enabled)
        self.assertFalse(PaymentProviderConfig.objects.get(code="cash_on_delivery").enabled)
        self.assertFalse(InstallmentProvider.objects.get(code="internal_manual").enabled)
        self.assertFalse(AIProviderProfile.objects.get(code="openai").enabled)
        self.assertFalse(AIProviderProfile.objects.get(code="deepseek").enabled)
        self.assertTrue(all(not item.enabled for item in StoreFeatureSetting.objects.all()))

    @override_settings(AI_PAID_PROVIDERS_ALLOWED=False, OPENAI_API_KEY="should-not-be-used")
    @patch("operations.ai_gateway._post")
    def test_paid_ai_provider_is_hard_blocked(self, post) -> None:  # type: ignore[no-untyped-def]
        provider = AIProviderProfile.objects.get(code="openai")
        provider.enabled = True
        provider.save(update_fields=("enabled", "updated_at"))
        alias = AIModelAlias.objects.get(provider=provider, workload="customer_chat")
        alias.enabled = True
        alias.save(update_fields=("enabled", "updated_at"))

        result = complete(
            workload="customer_chat",
            user_question="سلام",
            grounded_context="متن منبع‌دار",
        )

        self.assertIsNone(result)
        post.assert_not_called()

    @override_settings(
        AI_PAID_PROVIDERS_ALLOWED=False,
        SELF_HOSTED_AI_TIMEOUT_SECONDS=45,
    )
    @patch("operations.ai_gateway._post")
    def test_free_local_provider_rewrites_without_exposing_thinking(self, post) -> None:  # type: ignore[no-untyped-def]
        provider = AIProviderProfile.objects.get(code="qwen_private")
        provider.base_url = "http://127.0.0.1:11434/v1"
        provider.enabled = True
        provider.save(update_fields=("base_url", "enabled", "updated_at"))
        alias = AIModelAlias.objects.get(provider=provider, workload="customer_chat")
        alias.model_id = "gemma3:4b-it"
        alias.enabled = True
        alias.save(update_fields=("model_id", "enabled", "updated_at"))
        post.return_value = {
            "choices": [
                {
                    "message": {
                        "content": "<think>internal reasoning</think>سلام! چه کمکی ازم می‌خوای؟"
                    }
                }
            ],
            "usage": {"total_tokens": 12},
        }

        result = complete(
            workload="customer_chat",
            user_question="سلام",
            grounded_context="",
            response_mode="rewrite",
            draft_response="سلام! خوش آمدی.",
        )

        assert result is not None
        self.assertEqual(result.provider, "qwen_private")
        self.assertEqual(result.text, "سلام! چه کمکی ازم می‌خوای؟")
        self.assertNotIn("think", result.text)
        self.assertEqual(post.call_args.kwargs["timeout"], 45)

    def test_saved_for_later_is_user_scoped_and_idempotent_per_offer(self) -> None:
        offer = Offer.objects.filter(status="active").first()
        assert offer is not None
        first = save_for_later(user=self.user, offer_id=offer.id, quantity=1)
        replay = save_for_later(user=self.user, offer_id=offer.id, quantity=3)
        self.assertEqual(first.id, replay.id)
        self.assertEqual(saved_for_later_payload(self.user)[0]["quantity"], 3)

    def test_installment_quote_is_disabled_then_reproducibly_balanced(self) -> None:
        self.assertEqual(installment_quotes(amount_minor=100_000_003), [])
        provider = InstallmentProvider.objects.get(code="internal_manual")
        plan = InstallmentPlan.objects.get(provider=provider, code="internal-4x")
        provider.enabled = True
        provider.save(update_fields=("enabled", "updated_at"))
        plan.enabled = True
        plan.save(update_fields=("enabled", "updated_at"))
        quote = installment_quotes(amount_minor=100_000_003)[0]
        financed = quote["amount_minor"] + quote["fee_minor"] - quote["down_payment_minor"]
        self.assertEqual(sum(quote["installments_minor"]), financed)
        self.assertLessEqual(max(quote["installments_minor"]) - min(quote["installments_minor"]), 1)
        self.assertTrue(quote["requires_human_review"])

    def test_behavior_requires_consent_and_feed_enforces_stock(self) -> None:
        offer = Offer.objects.filter(status="active").select_related("sku").first()
        assert offer is not None
        with self.assertRaises(ExtensionError):
            record_behavior(
                event="view",
                surface="storefront",
                consent_scope="analytics",
                idempotency_key="behavior-no-consent",
                occurred_at=timezone.now(),
                user=self.user,
                sku_id=offer.sku_id,
            )
        event = record_behavior(
            event="view",
            surface="storefront",
            consent_scope="personalization",
            idempotency_key="behavior-with-consent",
            occurred_at=timezone.now(),
            user=self.user,
            sku_id=offer.sku_id,
        )
        self.assertEqual(event.event, BehaviorEvent.Event.VIEW)
        feed = recommendation_feed(user=self.user, personalization_enabled=True)
        stocked = set(
            str(item)
            for item in StockItem.objects.annotate(
                available_quantity=F("on_hand") - F("reserved") - F("damaged")
            )
            .filter(available_quantity__gt=0)
            .values_list("sku_id", flat=True)
        )
        self.assertTrue(all(item["sku_id"] in stocked for item in feed["results"]))
        self.assertFalse(any(item["sponsored"] for item in feed["results"]))
