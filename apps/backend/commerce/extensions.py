from __future__ import annotations

import hashlib
import uuid
from datetime import timedelta
from typing import Any

from django.db import transaction
from django.db.models import Q
from django.utils import timezone

from commerce.models import (
    CashOnDeliveryCollection,
    CheckoutSession,
    CreditApplication,
    InstallmentPlan,
    InstallmentProvider,
    Order,
    PaymentAttempt,
    PaymentIntent,
    PaymentProviderConfig,
    Promotion,
    SavedForLaterItem,
    ShippingTariffVersion,
    WebhookInbox,
)
from commerce.payment_providers import ProviderError, ZarinpalProvider
from commerce.services import CommerceError, _create_order, human_reference, request_hash
from core.crypto import stable_hash
from marketplace.models import Offer


def _offer_snapshot(offer: Offer) -> dict[str, Any]:
    price = offer.prices.filter(status="active").order_by("-starts_at").first()
    return {
        "offer_id": str(offer.id),
        "seller_id": str(offer.seller_id),
        "seller_name": offer.seller.display_name,
        "sku_id": str(offer.sku_id),
        "sku_name": offer.sku.name,
        "product_name": offer.sku.product.canonical_name,
        "price_minor": getattr(price, "final_minor", None),
        "currency": getattr(price, "currency", "IRR"),
    }


@transaction.atomic
def save_for_later(*, user: Any, offer_id: uuid.UUID, quantity: int) -> SavedForLaterItem:
    offer = (
        Offer.objects.select_related("seller", "sku__product")
        .prefetch_related("prices")
        .filter(pk=offer_id, status="active")
        .first()
    )
    if offer is None:
        raise CommerceError("offer_unavailable", "Offer is not available")
    item, _ = SavedForLaterItem.objects.update_or_create(
        user=user,
        offer=offer,
        defaults={"quantity": quantity, "selected_snapshot": _offer_snapshot(offer)},
    )
    return item


def saved_for_later_payload(user: Any) -> list[dict[str, Any]]:
    return [
        {
            "id": str(item.id),
            "offer_id": str(item.offer_id),
            "quantity": item.quantity,
            "snapshot": item.selected_snapshot,
            "saved_at": item.created_at,
        }
        for item in SavedForLaterItem.objects.filter(user=user).select_related("offer")
    ]


def validate_promotion(*, code: str, subtotal_minor: int, user: Any = None) -> dict[str, Any]:
    digest = hashlib.sha256(code.strip().casefold().encode()).hexdigest()
    now = timezone.now()
    promotion = (
        Promotion.objects.filter(
            coupon_code_hash=digest,
            status=Promotion.Status.ACTIVE,
            starts_at__lte=now,
        )
        .filter(Q(ends_at__isnull=True) | Q(ends_at__gt=now))
        .first()
    )
    if promotion is None:
        raise CommerceError("promotion_invalid", "Promotion code is invalid or expired")
    if subtotal_minor < promotion.minimum_subtotal_minor:
        raise CommerceError(
            "promotion_minimum",
            "Cart subtotal does not meet the promotion minimum",
            details={"minimum_subtotal_minor": promotion.minimum_subtotal_minor},
        )
    used = promotion.redemptions.exclude(status="released").count()
    if promotion.usage_limit is not None and used >= promotion.usage_limit:
        raise CommerceError("promotion_exhausted", "Promotion usage limit was reached")
    if user is not None and getattr(user, "is_authenticated", False):
        per_user = promotion.redemptions.filter(user=user).exclude(status="released").count()
        if per_user >= promotion.per_user_limit:
            raise CommerceError("promotion_user_limit", "Promotion user limit was reached")
    if promotion.value_type == Promotion.ValueType.PERCENT:
        amount = subtotal_minor * promotion.value // 10000
    else:
        amount = promotion.value
    if promotion.max_discount_minor is not None:
        amount = min(amount, promotion.max_discount_minor)
    amount = min(amount, subtotal_minor)
    return {
        "promotion_id": str(promotion.id),
        "code": promotion.code,
        "name": promotion.name,
        "scope": promotion.scope,
        "discount_minor": amount,
        "currency": promotion.currency,
        "stackable": promotion.stackable,
        "funding": promotion.funding,
    }


def payment_options(checkout: CheckoutSession) -> list[dict[str, Any]]:
    configs = {item.code: item for item in PaymentProviderConfig.objects.all()}
    options: list[dict[str, Any]] = []
    sandbox = configs.get("sandbox")
    if sandbox is None or sandbox.enabled:
        options.append(
            {
                "code": "sandbox",
                "name": "پرداخت آزمایشی",
                "enabled": True,
                "kind": "online",
                "sandbox": True,
            }
        )
    zarinpal = configs.get("zarinpal")
    if zarinpal and zarinpal.enabled and zarinpal.health in {"healthy", "unknown"}:
        options.append(
            {
                "code": "zarinpal",
                "name": zarinpal.display_name,
                "enabled": True,
                "kind": "online",
                "sandbox": zarinpal.sandbox,
            }
        )
    cod = configs.get("cash_on_delivery")
    if cod and cod.enabled:
        maximum = int(cod.public_settings.get("maximum_minor", 0) or 0)
        eligible = not maximum or checkout.total_minor <= maximum
        options.append(
            {
                "code": "cash_on_delivery",
                "name": cod.display_name,
                "enabled": eligible,
                "kind": "cod",
                "reason": "" if eligible else "order_total_exceeds_cod_limit",
            }
        )
    if InstallmentPlan.objects.filter(enabled=True, provider__enabled=True).exists():
        options.append(
            {
                "code": "installment",
                "name": "پرداخت اقساطی",
                "enabled": True,
                "kind": "installment",
            }
        )
    return options


def installment_quotes(*, amount_minor: int, currency: str = "IRR") -> list[dict[str, Any]]:
    quotes: list[dict[str, Any]] = []
    plans = InstallmentPlan.objects.filter(
        enabled=True,
        provider__enabled=True,
        currency=currency,
        minimum_minor__lte=amount_minor,
        maximum_minor__gte=amount_minor,
    ).select_related("provider")
    for plan in plans:
        down = amount_minor * plan.down_payment_bps // 10000
        fee = amount_minor * plan.fee_bps // 10000
        financed = amount_minor + fee - down
        base = financed // plan.installment_count
        remainder = financed % plan.installment_count
        schedule = [
            base + (1 if index < remainder else 0)
            for index in range(plan.installment_count)
        ]
        quotes.append(
            {
                "plan_id": str(plan.id),
                "provider": plan.provider.code,
                "provider_name": plan.provider.display_name,
                "name": plan.name,
                "amount_minor": amount_minor,
                "down_payment_minor": down,
                "fee_minor": fee,
                "installments_minor": schedule,
                "interval_days": plan.interval_days,
                "currency": currency,
                "requires_human_review": plan.provider.kind == InstallmentProvider.Kind.INTERNAL,
            }
        )
    return quotes


@transaction.atomic
def create_credit_application(
    *, user: Any, provider_id: uuid.UUID, requested_limit_minor: int, consent_reference: str
) -> CreditApplication:
    provider = InstallmentProvider.objects.filter(pk=provider_id, enabled=True).first()
    if provider is None:
        raise CommerceError("installment_provider_unavailable", "Installment provider is disabled")
    return CreditApplication.objects.create(
        public_number=human_reference("CRD", uuid.uuid4(), 14),
        user=user,
        provider=provider,
        requested_limit_minor=requested_limit_minor,
        consent_reference=consent_reference,
        status=CreditApplication.Status.SUBMITTED,
        rule_results=[{"code": "manual_review_required", "passed": True}],
    )


@transaction.atomic
def create_cod_order(*, checkout: CheckoutSession, actor: Any) -> Order:
    checkout = CheckoutSession.objects.select_for_update().get(pk=checkout.pk)
    config = PaymentProviderConfig.objects.filter(code="cash_on_delivery", enabled=True).first()
    if config is None:
        raise CommerceError("cod_disabled", "Cash on delivery is disabled")
    maximum = int(config.public_settings.get("maximum_minor", 0) or 0)
    if maximum and checkout.total_minor > maximum:
        raise CommerceError("cod_limit", "Order total exceeds cash-on-delivery limit")
    if checkout.status != CheckoutSession.Status.PAYMENT_PENDING:
        raise CommerceError("checkout_not_payable", "Checkout is not ready for payment")
    existing = Order.objects.filter(checkout=checkout).first()
    if existing is not None:
        return existing
    order = _create_order(
        checkout,
        actor=actor,
        transition_reason="Cash on delivery accepted",
        transition_channel="checkout",
    )
    CashOnDeliveryCollection.objects.create(
        order=order, amount_minor=checkout.total_minor, currency=checkout.currency
    )
    intent = PaymentIntent.objects.create(
        public_reference=human_reference("COD", checkout.id, 14),
        checkout=checkout,
        order=order,
        user=actor,
        provider="cash_on_delivery",
        amount_minor=checkout.total_minor,
        currency=checkout.currency,
        status=PaymentIntent.Status.AUTHORIZED,
        idempotency_key=f"cod:{checkout.id}",
        request_hash=request_hash({"checkout_id": str(checkout.id), "provider": "cod"}),
        expires_at=timezone.now() + timedelta(days=30),
    )
    PaymentAttempt.objects.create(
        intent=intent,
        sequence=1,
        provider_reference=human_reference("COD", intent.id, 16),
        public_token_hash=stable_hash(str(intent.id), purpose="cod-attempt-placeholder"),
        status=PaymentAttempt.Status.VERIFIED,
        verified_at=timezone.now(),
    )
    return order


def request_zarinpal(*, intent: PaymentIntent) -> tuple[str, str]:
    provider = ZarinpalProvider()
    try:
        result = provider.request_payment(
            amount_irr=intent.amount_minor,
            description=f"سفارش آرایشی {intent.public_reference}",
            payment_id=str(intent.id),
        )
    except ProviderError as exc:
        raise CommerceError(exc.code, str(exc)) from exc
    return result.reference, result.redirect_url


@transaction.atomic
def verify_zarinpal(*, authority: str, status: str) -> PaymentIntent:
    event_id = f"{authority}:{status.upper()}"[:160]
    inbox, _ = WebhookInbox.objects.get_or_create(
        provider="zarinpal",
        external_event_id=event_id,
        defaults={
            "signature_status": "server_verify_required",
            "payload_checksum": hashlib.sha256(event_id.encode()).hexdigest(),
            "payload_redacted": {"authority_suffix": authority[-8:], "status": status.upper()},
        },
    )
    attempt = (
        PaymentAttempt.objects.select_for_update()
        .select_related("intent__checkout")
        .filter(provider_reference=authority, intent__provider="zarinpal")
        .first()
    )
    if attempt is None:
        raise CommerceError("payment_not_found", "Payment authority was not found")
    intent = PaymentIntent.objects.select_for_update().get(pk=attempt.intent_id)
    if intent.status == PaymentIntent.Status.CAPTURED:
        inbox.status = WebhookInbox.Status.PROCESSED
        inbox.processed_at = timezone.now()
        inbox.save(update_fields=("status", "processed_at"))
        return intent
    if status.upper() != "OK":
        intent.status = PaymentIntent.Status.CANCELLED
        intent.failure_code = "customer_cancelled"
        intent.save(update_fields=("status", "failure_code", "updated_at"))
        inbox.status = WebhookInbox.Status.PROCESSED
        inbox.processed_at = timezone.now()
        inbox.save(update_fields=("status", "processed_at"))
        return intent
    try:
        result = ZarinpalProvider().verify_payment(
            amount_irr=intent.amount_minor, authority=authority
        )
    except ProviderError as exc:
        intent.status = PaymentIntent.Status.UNKNOWN
        intent.failure_code = exc.code
        intent.save(update_fields=("status", "failure_code", "updated_at"))
        raise CommerceError(exc.code, str(exc)) from exc
    if not result.captured:
        intent.status = PaymentIntent.Status.FAILED
        intent.failure_code = f"zarinpal_verify_{result.raw_status or 'unknown'}"
        intent.save(update_fields=("status", "failure_code", "updated_at"))
        inbox.status = WebhookInbox.Status.PROCESSED
        inbox.processed_at = timezone.now()
        inbox.save(update_fields=("status", "processed_at"))
        return intent
    if intent.checkout.expires_at <= timezone.now():
        intent.status = PaymentIntent.Status.UNKNOWN
        intent.failure_code = "capture_after_reservation_expiry"
        intent.save(update_fields=("status", "failure_code", "updated_at"))
        inbox.status = WebhookInbox.Status.PROCESSED
        inbox.processed_at = timezone.now()
        inbox.save(update_fields=("status", "processed_at"))
        return intent
    order = _create_order(intent.checkout)
    intent.order = order
    intent.status = PaymentIntent.Status.CAPTURED
    intent.captured_at = timezone.now()
    intent.save(update_fields=("order", "status", "captured_at", "updated_at"))
    attempt.status = PaymentAttempt.Status.VERIFIED
    attempt.verified_at = timezone.now()
    attempt.save(update_fields=("status", "verified_at"))
    inbox.signature_status = "verified_by_provider"
    inbox.status = WebhookInbox.Status.PROCESSED
    inbox.processed_at = timezone.now()
    inbox.save(update_fields=("signature_status", "status", "processed_at"))
    return intent


def active_shipping_tariffs() -> list[dict[str, Any]]:
    now = timezone.now()
    tariffs = (
        ShippingTariffVersion.objects.filter(active=True, starts_at__lte=now)
        .filter(Q(ends_at__isnull=True) | Q(ends_at__gt=now))
        .select_related("service", "zone")
        .prefetch_related("weight_bands")
    )
    return [
        {
            "id": str(item.id),
            "service": item.service.code,
            "zone": item.zone.code,
            "version": item.version,
            "currency": item.currency,
            "cod_enabled": item.cod_enabled,
            "bands": [
                {
                    "minimum_grams": band.minimum_grams,
                    "maximum_grams": band.maximum_grams,
                    "base_minor": band.base_minor,
                    "excess_per_kg_minor": band.excess_per_kg_minor,
                }
                for band in item.weight_bands.all()
            ],
        }
        for item in tariffs
    ]
