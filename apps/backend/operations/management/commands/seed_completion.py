from __future__ import annotations

from django.conf import settings
from django.core.management.base import BaseCommand

from commerce.models import (
    InstallmentPlan,
    InstallmentProvider,
    PaymentProviderConfig,
)
from operations.models import (
    AIModelAlias,
    AIProviderProfile,
    CustomerTier,
    StoreFeatureSetting,
    SubscriptionPlan,
)


class Command(BaseCommand):
    help = "Seed safe defaults for store-management, payment, installment and AI extensions."

    def handle(self, *args, **options) -> None:  # type: ignore[no-untyped-def]
        providers = {
            "sandbox": {
                "display_name": "پرداخت آزمایشی",
                "enabled": True,
                "sandbox": True,
                "supported_methods": ["online"],
                "health": "healthy",
            },
            "zarinpal": {
                "display_name": "زرین‌پال",
                "enabled": False,
                "sandbox": True,
                "supported_methods": ["online"],
                "health": "unknown",
            },
            "cash_on_delivery": {
                "display_name": "پرداخت در محل",
                "enabled": False,
                "sandbox": False,
                "supported_methods": ["cod"],
                "public_settings": {"maximum_minor": 0, "allowed_cities": []},
                "health": "unknown",
            },
        }
        for code, defaults in providers.items():
            PaymentProviderConfig.objects.update_or_create(code=code, defaults=defaults)

        internal, _ = InstallmentProvider.objects.update_or_create(
            code="internal_manual",
            defaults={
                "display_name": "اعتبار داخلی با بررسی انسانی",
                "kind": InstallmentProvider.Kind.INTERNAL,
                "enabled": False,
                "settings": {
                    "sandbox": True,
                    "requires_human_decision": True,
                    "late_fee_default_bps": 0,
                },
                "health": "unknown",
            },
        )
        InstallmentPlan.objects.update_or_create(
            provider=internal,
            code="internal-4x",
            defaults={
                "name": "چهار قسط آزمایشی",
                "installment_count": 4,
                "interval_days": 30,
                "minimum_minor": 10_000_000,
                "maximum_minor": 500_000_000,
                "down_payment_bps": 2500,
                "fee_bps": 0,
                "enabled": False,
                "rules": {"terms_version": "draft-legal-review-required"},
            },
        )

        for key in (
            "zarinpal_live",
            "kavenegar_live",
            "cash_on_delivery",
            "internal_installments",
            "external_installments",
            "paid_subscriptions",
            "behavioral_personalization",
            "openai",
            "deepseek",
            "ai_audio_publish",
        ):
            StoreFeatureSetting.objects.update_or_create(
                key=key,
                scope=StoreFeatureSetting.Scope.GLOBAL,
                seller=None,
                defaults={
                    "enabled": False,
                    "rollout_percent": 0,
                    "kill_switch": False,
                    "configuration": {"rollout_order": ["staff", 5, 25, 100]},
                    "change_reason": "Safe initial state; credentials and UAT are required",
                },
            )

        ai_profiles = {
            "openai": ("openai", "OpenAI Responses", "https://api.openai.com/v1"),
            "deepseek": ("deepseek", "DeepSeek", "https://api.deepseek.com"),
            "qwen_private": (
                "self_hosted",
                "Local Gemma 3 (llama.cpp/vLLM)",
                settings.SELF_HOSTED_AI_BASE_URL or "http://vllm:8000/v1",
            ),
        }
        for priority, (code, profile_data) in enumerate(ai_profiles.items(), start=1):
            kind, name, base_url = profile_data
            profile, _ = AIProviderProfile.objects.update_or_create(
                code=code,
                defaults={
                    "kind": kind,
                    "display_name": name,
                    "base_url": base_url,
                    "enabled": settings.SELF_HOSTED_AI_ENABLED
                    if code == "qwen_private"
                    else False,
                    "priority": priority * 10,
                    "health": "unknown",
                    "data_classification_limit": "public",
                },
            )
            model_id = {
                "openai": "config-required",
                "deepseek": "config-required",
                "qwen_private": settings.SELF_HOSTED_AI_MODEL,
            }[code]
            AIModelAlias.objects.update_or_create(
                alias=f"customer-chat-{code}",
                defaults={
                    "provider": profile,
                    "model_id": model_id,
                    "workload": "customer_chat",
                    "enabled": settings.SELF_HOSTED_AI_ENABLED
                    if code == "qwen_private"
                    else False,
                    "configuration": {"grounding_required": True},
                },
            )

        for rank, code, name, minimum, multiplier in (
            (1, "basic", "پایه", 0, 10000),
            (2, "silver", "نقره‌ای", 200_000_000, 11000),
            (3, "gold", "طلایی", 800_000_000, 12500),
        ):
            CustomerTier.objects.update_or_create(
                code=code,
                defaults={
                    "name": name,
                    "rank": rank,
                    "minimum_net_spend_minor": minimum,
                    "point_multiplier_bps": multiplier,
                    "benefits": {},
                    "active": True,
                },
            )
        SubscriptionPlan.objects.update_or_create(
            code="plus-annual",
            defaults={
                "name": "آرایشی پلاس سالانه",
                "description": "پیش‌نویس پلن؛ تا اتصال پرداخت و UAT غیرفعال است.",
                "billing_period_days": 365,
                "price_minor": 0,
                "benefits": {"priority_support": True},
                "enabled": False,
                "version": 1,
            },
        )
        self.stdout.write(self.style.SUCCESS("Completion defaults seeded safely."))
