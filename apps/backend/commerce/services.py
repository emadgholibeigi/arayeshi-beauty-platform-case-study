from __future__ import annotations

import hashlib
import hmac
import json
import secrets
import uuid
from collections import defaultdict
from datetime import timedelta
from typing import Any

from django.conf import settings
from django.db import transaction
from django.db.models import Count, Q
from django.utils import timezone

from catalog.models import SKU
from core.crypto import redact, request_hash, stable_hash
from core.services import enqueue_event
from marketplace.models import InventoryJournal, Offer, OfferPrice, Seller, StockItem
from marketplace.services import offer_public_payload, seller_compliance_ready

from .models import (
    BundleDefinition,
    Cart,
    CartLine,
    CheckoutConsent,
    CheckoutEvent,
    CheckoutLine,
    CheckoutSession,
    GiftInstruction,
    GiftReceipt,
    GiftWrapOption,
    InventoryReservation,
    Invoice,
    Order,
    OrderLine,
    OrderTransition,
    PaymentAttempt,
    PaymentIntent,
    PickupPoint,
    PickupReservation,
    PreorderCampaign,
    PreorderReservation,
    PriceComponent,
    Promotion,
    PromotionRedemption,
    ReconciliationItem,
    ReconciliationRun,
    SampleRule,
    SellerOrder,
    ShippingRate,
    ShippingService,
    ShippingZone,
    WaitlistEntry,
    WebhookInbox,
)


class CommerceError(ValueError):
    def __init__(self, code: str, message: str, *, details: Any = None) -> None:
        super().__init__(message)
        self.code = code
        self.details = details


def _now() -> Any:
    return timezone.now()


def _active_window(start: Any, end: Any, now: Any | None = None) -> bool:
    current = now or _now()
    return start <= current and (end is None or end > current)


def cart_token_hash(token: str) -> str:
    return stable_hash(token, purpose="guest-cart-token")


def payment_attempt_token(attempt_id: Any) -> str:
    material = f"{attempt_id}:{settings.SANDBOX_PAYMENT_SECRET}".encode()
    return hmac.new(settings.SECRET_KEY.encode(), material, hashlib.sha256).hexdigest()


def human_reference(prefix: str, value: Any, length: int = 12) -> str:
    digest = (
        hmac.new(settings.SECRET_KEY.encode(), f"{prefix}:{value}".encode(), hashlib.sha256)
        .hexdigest()[:length]
        .upper()
    )
    return f"{prefix}-{timezone.localdate():%y%m%d}-{digest}"


def create_or_get_cart(*, user: Any = None, currency: str = "IRR") -> tuple[Cart, str | None]:
    now = _now()
    if getattr(user, "is_authenticated", False):
        cart = Cart.objects.filter(
            user=user, currency=currency, status=Cart.Status.ACTIVE, expires_at__gt=now
        ).first()
        if cart:
            return cart, None
        Cart.objects.filter(user=user, currency=currency, status=Cart.Status.ACTIVE).update(
            status=Cart.Status.EXPIRED
        )
        return (
            Cart.objects.create(
                user=user,
                guest_token_hash=None,
                currency=currency,
                expires_at=now + timedelta(days=settings.CART_TTL_DAYS),
            ),
            None,
        )
    raw_token = secrets.token_urlsafe(32)
    cart = Cart.objects.create(
        guest_token_hash=cart_token_hash(raw_token),
        currency=currency,
        expires_at=now + timedelta(days=settings.CART_TTL_DAYS),
    )
    return cart, raw_token


def resolve_cart(*, user: Any = None, guest_token: str = "", for_update: bool = False) -> Cart:
    query = Cart.objects.select_for_update() if for_update else Cart.objects
    now = _now()
    if getattr(user, "is_authenticated", False):
        cart = query.filter(user=user, status=Cart.Status.ACTIVE, expires_at__gt=now).first()
    elif guest_token:
        cart = query.filter(
            guest_token_hash=cart_token_hash(guest_token),
            status=Cart.Status.ACTIVE,
            expires_at__gt=now,
        ).first()
    else:
        cart = None
    if cart is None:
        raise CommerceError("cart_not_found", "Active cart was not found")
    return cart


def _price_snapshot(offer: Offer) -> dict[str, Any]:
    public = offer_public_payload(offer)
    price = json.loads(json.dumps(public["price"], default=str))
    return {
        "offer_id": str(offer.id),
        "seller_id": str(offer.seller_id),
        "seller_name": offer.seller.display_name,
        "sku_id": str(offer.sku_id),
        "sku_code": offer.sku.code,
        "sku_name": offer.sku.name,
        "product_name": offer.sku.product.canonical_name,
        "product_slug": offer.sku.product.slug,
        "warehouse_id": str(offer.warehouse_id),
        "price": price,
        "available": public["available"],
        "lead_time_hours": offer.lead_time_hours,
        "purchaseable": public["purchaseable"],
        "unavailable_reasons": public["unavailable_reasons"],
        "offer_updated_at": offer.updated_at.isoformat(),
        "inventory_updated_at": (
            public["inventory_updated_at"].isoformat() if public["inventory_updated_at"] else None
        ),
    }


def _offer_for_cart(offer_id: Any) -> Offer:
    offer = (
        Offer.objects.select_related(
            "seller", "sku__product__brand", "sku__product__category", "warehouse"
        )
        .filter(pk=offer_id)
        .first()
    )
    if offer is None:
        raise CommerceError("offer_not_found", "Offer was not found")
    return offer


@transaction.atomic
def add_cart_line(
    *,
    cart: Cart,
    offer_id: Any,
    quantity: int,
    fulfillment_mode: str = CartLine.FulfillmentMode.REGULAR,
) -> CartLine:
    cart = Cart.objects.select_for_update().get(pk=cart.pk)
    if cart.status != Cart.Status.ACTIVE or cart.expires_at <= _now():
        raise CommerceError("cart_expired", "Cart is no longer active")
    offer = _offer_for_cart(offer_id)
    snapshot = _price_snapshot(offer)
    if fulfillment_mode == CartLine.FulfillmentMode.PREORDER:
        campaign = PreorderCampaign.objects.filter(
            offer=offer,
            status=PreorderCampaign.Status.ACTIVE,
            starts_at__lte=_now(),
            ends_at__gt=_now(),
        ).first()
        compliant, reasons = seller_compliance_ready(offer.seller, offer.sku)
        if campaign is None or not compliant or snapshot["price"] is None:
            raise CommerceError(
                "preorder_unavailable",
                "Preorder is not currently available",
                details=reasons,
            )
        if campaign.reserved + quantity > campaign.capacity:
            raise CommerceError("preorder_capacity", "Preorder capacity is insufficient")
    elif not snapshot["purchaseable"]:
        raise CommerceError(
            "offer_not_purchaseable",
            "Offer is not currently purchaseable",
            details=snapshot["unavailable_reasons"],
        )
    if quantity < offer.min_order_quantity or quantity > offer.max_order_quantity:
        raise CommerceError(
            "quantity_limit",
            f"Quantity must be between {offer.min_order_quantity} and {offer.max_order_quantity}",
        )
    line = CartLine.objects.filter(
        cart=cart,
        offer=offer,
        fulfillment_mode=fulfillment_mode,
        bundle__isnull=True,
    ).first()
    if line:
        line.quantity = quantity
        line.selected_snapshot = snapshot
        line.version += 1
        line.save()
    else:
        line = CartLine.objects.create(
            cart=cart,
            offer=offer,
            quantity=quantity,
            fulfillment_mode=fulfillment_mode,
            selected_snapshot=snapshot,
        )
    cart.version += 1
    cart.expires_at = _now() + timedelta(days=settings.CART_TTL_DAYS)
    cart.save(update_fields=("version", "expires_at", "updated_at"))
    return line


@transaction.atomic
def add_bundle(*, cart: Cart, bundle_id: Any, offers: dict[str, str]) -> list[CartLine]:
    cart = Cart.objects.select_for_update().get(pk=cart.pk)
    bundle = (
        BundleDefinition.objects.filter(
            pk=bundle_id,
            status=BundleDefinition.Status.ACTIVE,
            starts_at__lte=_now(),
        )
        .filter(Q(ends_at__isnull=True) | Q(ends_at__gt=_now()))
        .first()
    )
    if bundle is None:
        raise CommerceError("bundle_unavailable", "Bundle is not available")
    group = uuid.uuid4()
    created: list[CartLine] = []
    expected_components = {str(item["sku_id"]): int(item["quantity"]) for item in bundle.components}
    if set(expected_components) != set(offers):
        raise CommerceError("bundle_components", "Every bundle component needs an exact offer")
    for sku_id, component_quantity in expected_components.items():
        offer = _offer_for_cart(offers[sku_id])
        if str(offer.sku_id) != sku_id:
            raise CommerceError("bundle_offer_mismatch", "Bundle offer does not match its SKU")
        snapshot = _price_snapshot(offer)
        if not snapshot["purchaseable"] or snapshot["available"] < component_quantity:
            raise CommerceError("bundle_stock", "A bundle component is unavailable")
        created.append(
            CartLine.objects.create(
                cart=cart,
                offer=offer,
                quantity=component_quantity,
                bundle=bundle,
                bundle_group=group,
                selected_snapshot=snapshot,
            )
        )
    cart.version += 1
    cart.save(update_fields=("version", "updated_at"))
    return created


@transaction.atomic
def update_cart_line(*, cart: Cart, line_id: Any, quantity: int) -> CartLine:
    cart = Cart.objects.select_for_update().get(pk=cart.pk)
    line = cart.lines.select_for_update().select_related("offer").filter(pk=line_id).first()
    if line is None:
        raise CommerceError("cart_line_not_found", "Cart line was not found")
    if line.bundle_id:
        raise CommerceError("bundle_atomic", "Bundle quantities must be changed as one bundle")
    if quantity < line.offer.min_order_quantity or quantity > line.offer.max_order_quantity:
        raise CommerceError("quantity_limit", "Quantity is outside the offer limits")
    line.quantity = quantity
    line.version += 1
    line.save()
    cart.version += 1
    cart.save(update_fields=("version", "updated_at"))
    return line


@transaction.atomic
def remove_cart_line(*, cart: Cart, line_id: Any) -> None:
    cart = Cart.objects.select_for_update().get(pk=cart.pk)
    line = cart.lines.filter(pk=line_id).first()
    if line is None:
        raise CommerceError("cart_line_not_found", "Cart line was not found")
    if line.bundle_group:
        cart.lines.filter(bundle_group=line.bundle_group).delete()
    else:
        line.delete()
    cart.version += 1
    cart.save(update_fields=("version", "updated_at"))


@transaction.atomic
def merge_guest_cart(*, user: Any, guest_token: str, currency: str = "IRR") -> Cart:
    guest = resolve_cart(guest_token=guest_token, for_update=True)
    target, _ = create_or_get_cart(user=user, currency=currency)
    target = Cart.objects.select_for_update().get(pk=target.pk)
    for line in guest.lines.select_related("offer"):
        existing = target.lines.filter(
            offer=line.offer,
            fulfillment_mode=line.fulfillment_mode,
            bundle_group=line.bundle_group,
        ).first()
        if existing:
            combined = min(existing.quantity + line.quantity, line.offer.max_order_quantity)
            existing.quantity = combined
            existing.version += 1
            existing.save()
        else:
            line.pk = None
            line.cart = target
            line.save()
    guest.lines.all().delete()
    guest.status = Cart.Status.CONVERTED
    guest.save(update_fields=("status", "updated_at"))
    target.version += 1
    target.save(update_fields=("version", "updated_at"))
    return target


def cart_payload(cart: Cart) -> dict[str, Any]:
    lines = []
    subtotal = 0
    currency = cart.currency
    for line in cart.lines.select_related(
        "offer__seller", "offer__sku__product", "offer__warehouse", "bundle"
    ):
        current = _price_snapshot(line.offer)
        price = current["price"]
        estimated = (price["final_minor"] if price else 0) * line.quantity
        subtotal += estimated
        changes = []
        original = line.selected_snapshot
        if original.get("price") != current.get("price"):
            changes.append("price_changed")
        if original.get("lead_time_hours") != current.get("lead_time_hours"):
            changes.append("lead_time_changed")
        if current["available"] < line.quantity and line.fulfillment_mode == "regular":
            changes.append("inventory_changed")
        if not current["purchaseable"] and line.fulfillment_mode == "regular":
            changes.append("offer_unavailable")
        lines.append(
            {
                "id": str(line.id),
                "offer_id": str(line.offer_id),
                "quantity": line.quantity,
                "fulfillment_mode": line.fulfillment_mode,
                "bundle": (
                    {"id": str(line.bundle_id), "name": line.bundle.name}
                    if line.bundle is not None
                    else None
                ),
                "snapshot": line.selected_snapshot,
                "current": current,
                "changes": changes,
                "estimated_total_minor": estimated,
            }
        )
    return {
        "id": str(cart.id),
        "currency": currency,
        "status": cart.status,
        "version": cart.version,
        "expires_at": cart.expires_at,
        "lines": lines,
        "estimated_total_minor": subtotal,
        "notice": "Cart totals are estimates until an online checkout quote reserves inventory.",
    }


def resolve_zone(address: dict[str, Any]) -> ShippingZone:
    country = str(address.get("country_code", "")).upper()
    region = str(address.get("region_code", ""))
    postal = str(address.get("postal_code", ""))
    zones = ShippingZone.objects.filter(country_code=country, active=True).order_by("code")
    for zone in zones:
        if region and region in zone.excluded_region_codes:
            continue
        if zone.region_codes and region not in zone.region_codes:
            continue
        if zone.postal_prefixes and not any(
            postal.startswith(item) for item in zone.postal_prefixes
        ):
            continue
        return zone
    raise CommerceError(
        "shipping_region_unavailable",
        "No approved shipping zone covers this address",
    )


def shipping_options(*, cart: Cart, address: dict[str, Any]) -> dict[str, Any]:
    zone = resolve_zone(address)
    grouped: dict[str, dict[str, Any]] = {}
    for line in cart.lines.select_related("offer__seller"):
        seller_id = str(line.offer.seller_id)
        item = grouped.setdefault(
            seller_id,
            {"seller_id": seller_id, "seller_name": line.offer.seller.display_name, "quantity": 0},
        )
        item["quantity"] += line.quantity
    output = []
    now = _now()
    for seller_id, group in grouped.items():
        rates = (
            ShippingRate.objects.select_related("service", "zone")
            .filter(
                zone=zone,
                currency=cart.currency,
                active=True,
                starts_at__lte=now,
                service__status=ShippingService.Status.ACTIVE,
            )
            .filter(Q(ends_at__isnull=True) | Q(ends_at__gt=now))
            .filter(Q(seller_id=seller_id) | Q(seller__isnull=True))
            .order_by("base_minor", "service__maximum_hours")
        )
        choices = []
        for rate in rates:
            amount = rate.base_minor + rate.per_item_minor * group["quantity"]
            choices.append(
                {
                    "rate_id": str(rate.id),
                    "service_id": str(rate.service_id),
                    "service_code": rate.service.code,
                    "name": rate.service.name,
                    "kind": rate.service.kind,
                    "provider": rate.service.provider,
                    "amount_minor": amount,
                    "minimum_hours": rate.service.minimum_hours,
                    "maximum_hours": rate.service.maximum_hours,
                    "cutoff_hour_local": rate.cutoff_hour_local,
                }
            )
        pickup_points = [
            {
                "id": str(point.id),
                "code": point.code,
                "name": point.name,
                "city": point.city,
                "hours": point.hours,
                "hold_hours": point.hold_hours,
            }
            for point in PickupPoint.objects.filter(
                zone=zone, status=PickupPoint.Status.ACTIVE
            ).filter(Q(seller_id=seller_id) | Q(seller__isnull=True))
        ]
        if not choices and not pickup_points:
            raise CommerceError(
                "shipping_method_unavailable",
                f"No shipping method is available for seller {group['seller_name']}",
            )
        output.append({**group, "rates": choices, "pickup_points": pickup_points})
    return {"zone": {"id": str(zone.id), "code": zone.code, "name": zone.name}, "sellers": output}


def _promotion_matches(
    promotion: Promotion,
    *,
    user: Any,
    seller_id: str | None = None,
    sku: SKU | None = None,
    subtotal: int,
    channel: str,
) -> bool:
    rules = promotion.rules
    if subtotal < promotion.minimum_subtotal_minor:
        return False
    if rules.get("channels") and channel not in rules["channels"]:
        return False
    if seller_id and rules.get("seller_ids") and seller_id not in rules["seller_ids"]:
        return False
    if sku:
        if rules.get("sku_ids") and str(sku.id) not in rules["sku_ids"]:
            return False
        if rules.get("brand_ids") and str(sku.product.brand_id) not in rules["brand_ids"]:
            return False
        if rules.get("category_ids") and str(sku.product.category_id) not in rules["category_ids"]:
            return False
    if rules.get("first_order") and getattr(user, "is_authenticated", False):
        if Order.objects.filter(user=user).exists():
            return False
    elif rules.get("first_order"):
        return False
    if (
        promotion.usage_limit is not None
        and promotion.redemptions.filter(status__in=("reserved", "consumed")).count()
        >= promotion.usage_limit
    ):
        return False
    if (
        getattr(user, "is_authenticated", False)
        and promotion.redemptions.filter(user=user, status__in=("reserved", "consumed")).count()
        >= promotion.per_user_limit
    ):
        return False
    return True


def _discount(promotion: Promotion, base: int, *, pending_budget_minor: int = 0) -> int:
    if promotion.value_type == Promotion.ValueType.PERCENT:
        value = base * min(promotion.value, 10000) // 10000
    else:
        value = min(promotion.value, base)
    if promotion.max_discount_minor is not None:
        value = min(value, promotion.max_discount_minor)
    if promotion.budget_minor is not None:
        value = min(
            value,
            max(
                promotion.budget_minor - promotion.consumed_budget_minor - pending_budget_minor,
                0,
            ),
        )
    return max(value, 0)


def _allocate(total: int, weighted_ids: list[tuple[str, int]]) -> dict[str, int]:
    if total <= 0 or not weighted_ids:
        return {identifier: 0 for identifier, _ in weighted_ids}
    weight_sum = sum(max(weight, 0) for _, weight in weighted_ids)
    if weight_sum <= 0:
        return {identifier: 0 for identifier, _ in weighted_ids}
    result = {
        identifier: total * max(weight, 0) // weight_sum for identifier, weight in weighted_ids
    }
    remainder = total - sum(result.values())
    for identifier, _ in sorted(weighted_ids, key=lambda item: item[0])[:remainder]:
        result[identifier] += 1
    return result


def _active_promotions(currency: str, coupon_code: str = "") -> list[Promotion]:
    now = _now()
    promotions = list(
        Promotion.objects.select_for_update()
        .filter(
            currency=currency,
            status=Promotion.Status.ACTIVE,
            starts_at__lte=now,
        )
        .filter(Q(ends_at__isnull=True) | Q(ends_at__gt=now))
        .order_by("priority", "code")
    )
    if coupon_code:
        digest = stable_hash(coupon_code.strip().upper(), purpose="promotion-coupon")
        promotions = [item for item in promotions if item.coupon_code_hash in (None, digest)]
        if not any(item.coupon_code_hash == digest for item in promotions):
            raise CommerceError("coupon_invalid", "Coupon is invalid or unavailable")
    else:
        promotions = [item for item in promotions if item.coupon_code_hash is None]
    return promotions


def _product_snapshot(offer: Offer) -> dict[str, Any]:
    product = offer.sku.product
    revision = product.published_revision
    media = revision.data.get("media", []) if revision else []
    return {
        "product_id": str(product.id),
        "product_revision_id": str(revision.id) if revision else None,
        "product_revision": revision.revision_number if revision else None,
        "product_name": product.canonical_name,
        "product_slug": product.slug,
        "brand_id": str(product.brand_id),
        "brand_name": product.brand.canonical_name,
        "category_id": str(product.category_id),
        "sku_id": str(offer.sku_id),
        "sku_revision_id": str(offer.sku.published_revision_id),
        "sku_code": offer.sku.code,
        "sku_name": offer.sku.name,
        "shade_name": offer.sku.shade_name,
        "image": media[0] if media else None,
        "formula_market": offer.sku.market,
    }


def _validate_product_restrictions(
    offer: Offer, *, address: dict[str, Any], age_confirmed: bool
) -> None:
    revision = offer.sku.product.published_revision
    data = revision.data if revision else {}
    if data.get("age_restricted") and not age_confirmed:
        raise CommerceError("age_confirmation_required", "Age confirmation is required")
    blocked = set(data.get("shipping_restrictions", {}).get("blocked_countries", []))
    if address.get("country_code") in blocked:
        raise CommerceError("destination_restricted", "This item cannot ship to the destination")


def _inventory_event(
    *,
    stock: StockItem,
    actor: Any,
    event_type: str,
    reserved_delta: int,
    on_hand_delta: int,
    reference_type: str,
    reference_id: str,
    idempotency_key: str,
) -> InventoryJournal:
    existing = stock.journal.filter(idempotency_key=idempotency_key).first()
    if existing:
        if (
            existing.reserved_delta != reserved_delta
            or existing.on_hand_delta != on_hand_delta
            or existing.reference_id != reference_id
        ):
            raise CommerceError("inventory_idempotency_conflict", "Inventory key payload changed")
        return existing
    new_on_hand = stock.on_hand + on_hand_delta
    new_reserved = stock.reserved + reserved_delta
    if new_on_hand < 0 or new_reserved < 0 or new_reserved + stock.damaged > new_on_hand:
        raise CommerceError(
            "inventory_invariant", "Inventory reservation invariant would be broken"
        )
    stock.on_hand = new_on_hand
    stock.reserved = new_reserved
    stock.version += 1
    stock.source_label = "Phase 5 authoritative checkout inventory service"
    stock.source_timestamp = _now()
    stock.freshness_expires_at = _now() + timedelta(hours=settings.INVENTORY_FRESHNESS_HOURS)
    stock.save()
    return InventoryJournal.objects.create(
        stock_item=stock,
        event_type=event_type,
        on_hand_delta=on_hand_delta,
        reserved_delta=reserved_delta,
        damaged_delta=0,
        on_hand_after=stock.on_hand,
        reserved_after=stock.reserved,
        damaged_after=stock.damaged,
        available_after=stock.available,
        reason_code="checkout_reservation",
        reference_type=reference_type,
        reference_id=reference_id,
        idempotency_key=idempotency_key,
        source_label="Phase 5 authoritative checkout inventory service",
        source_timestamp=_now(),
        actor=actor if getattr(actor, "is_authenticated", False) else None,
    )


def _expire_checkout_locked(checkout: CheckoutSession, *, actor: Any = None) -> None:
    if checkout.status in (CheckoutSession.Status.COMPLETED, CheckoutSession.Status.CANCELLED):
        return
    for reservation in checkout.inventory_reservations.select_related("stock_item").filter(
        status=InventoryReservation.Status.ACTIVE
    ):
        stock = StockItem.objects.select_for_update().get(pk=reservation.stock_item_id)
        _inventory_event(
            stock=stock,
            actor=actor,
            event_type=InventoryJournal.EventType.RELEASE,
            reserved_delta=-reservation.quantity,
            on_hand_delta=0,
            reference_type="checkout",
            reference_id=str(checkout.id),
            idempotency_key=f"checkout-release:{reservation.id}",
        )
        reservation.status = (
            InventoryReservation.Status.EXPIRED
            if checkout.expires_at <= _now()
            else InventoryReservation.Status.RELEASED
        )
        reservation.released_at = _now()
        reservation.save(update_fields=("status", "released_at", "updated_at"))
    for preorder in checkout.preorder_reservations.select_related("campaign").filter(
        status="active"
    ):
        campaign = PreorderCampaign.objects.select_for_update().get(pk=preorder.campaign_id)
        campaign.reserved = max(campaign.reserved - preorder.quantity, 0)
        campaign.save(update_fields=("reserved", "updated_at"))
        preorder.status = "expired" if checkout.expires_at <= _now() else "released"
        preorder.save(update_fields=("status", "updated_at"))
    for redemption in checkout.promotionredemption_set.select_related("promotion").filter(
        status="reserved"
    ):
        promotion = Promotion.objects.select_for_update().get(pk=redemption.promotion_id)
        promotion.consumed_budget_minor = max(
            promotion.consumed_budget_minor - redemption.amount_minor, 0
        )
        promotion.save(update_fields=("consumed_budget_minor", "updated_at"))
        redemption.status = "released"
        redemption.save(update_fields=("status",))
    checkout.status = (
        CheckoutSession.Status.EXPIRED
        if checkout.expires_at <= _now()
        else CheckoutSession.Status.CANCELLED
    )
    checkout.save(update_fields=("status", "updated_at"))
    CheckoutEvent.objects.create(
        checkout=checkout,
        event_type=checkout.status,
        actor=actor if getattr(actor, "is_authenticated", False) else None,
        reason="Reservation released",
    )


@transaction.atomic
def expire_reservations(*, limit: int = 500) -> int:
    ids = list(
        CheckoutSession.objects.filter(
            status__in=(CheckoutSession.Status.QUOTED, CheckoutSession.Status.PAYMENT_PENDING),
            expires_at__lte=_now(),
        ).values_list("id", flat=True)[:limit]
    )
    count = 0
    for checkout_id in ids:
        checkout = CheckoutSession.objects.select_for_update().get(pk=checkout_id)
        _expire_checkout_locked(checkout)
        count += 1
    return count


def _chosen_shipping(
    *,
    cart: Cart,
    address: dict[str, Any],
    choices: dict[str, Any],
    seller_quantities: dict[str, int],
    seller_subtotals: dict[str, int],
) -> tuple[dict[str, Any], int]:
    available = shipping_options(cart=cart, address=address)
    result: dict[str, Any] = {}
    total = 0
    for seller in available["sellers"]:
        seller_id = seller["seller_id"]
        selected = choices.get(seller_id, {})
        pickup_id = str(selected.get("pickup_point_id", ""))
        if pickup_id:
            pickup = next(
                (item for item in seller["pickup_points"] if item["id"] == pickup_id), None
            )
            if pickup is None:
                raise CommerceError("pickup_invalid", "Selected pickup point is unavailable")
            result[seller_id] = {"kind": "pickup", "pickup_point": pickup, "amount_minor": 0}
            continue
        service_id = str(selected.get("service_id", ""))
        candidates = seller["rates"]
        rate = next((item for item in candidates if item["service_id"] == service_id), None)
        if rate is None and candidates:
            rate = min(candidates, key=lambda item: (item["amount_minor"], item["maximum_hours"]))
        if rate is None:
            raise CommerceError("shipping_selection_required", "Shipping selection is required")
        db_rate = ShippingRate.objects.get(pk=rate["rate_id"])
        amount = rate["amount_minor"]
        if (
            db_rate.free_above_minor is not None
            and seller_subtotals[seller_id] >= db_rate.free_above_minor
        ):
            amount = 0
        result[seller_id] = {"kind": "delivery", **rate, "amount_minor": amount}
        total += amount
    return result, total


@transaction.atomic
def create_checkout(
    *,
    cart: Cart,
    actor: Any,
    payload: dict[str, Any],
    idempotency_key: str,
) -> CheckoutSession:
    cart = Cart.objects.select_for_update().get(pk=cart.pk)
    digest = request_hash(payload)
    existing = CheckoutSession.objects.filter(cart=cart, idempotency_key=idempotency_key).first()
    if existing:
        if existing.request_hash != digest:
            raise CommerceError("idempotency_conflict", "Checkout key was reused with new data")
        return existing
    if not cart.lines.exists():
        raise CommerceError("empty_cart", "Cart has no lines")
    previous = CheckoutSession.objects.select_for_update().filter(
        cart=cart,
        status__in=(CheckoutSession.Status.QUOTED, CheckoutSession.Status.PAYMENT_PENDING),
    )
    for prior_checkout in previous:
        _expire_checkout_locked(prior_checkout, actor=actor)
    address = dict(payload["address"])
    resolve_zone(address)
    line_rows = list(cart.lines.select_related("offer").order_by("offer_id", "id"))
    offer_ids = sorted({item.offer_id for item in line_rows}, key=str)
    locked_offers = {
        item.id: item
        for item in Offer.objects.select_for_update()
        .select_related("seller", "sku__product__brand", "sku__product__category", "warehouse")
        .filter(id__in=offer_ids)
    }
    list(OfferPrice.objects.select_for_update().filter(offer_id__in=offer_ids))
    stock_keys = {
        (
            locked_offers[item.offer_id].warehouse_id,
            locked_offers[item.offer_id].sku_id,
        )
        for item in line_rows
    }
    locked_stocks = {
        (item.warehouse_id, item.sku_id): item
        for item in StockItem.objects.select_for_update()
        .filter(
            warehouse_id__in=[key[0] for key in stock_keys],
            sku_id__in=[key[1] for key in stock_keys],
        )
        .order_by("id")
    }
    current_lines: list[dict[str, Any]] = []
    changes: list[dict[str, Any]] = []
    stock_requirements: defaultdict[tuple[Any, Any], int] = defaultdict(int)
    preorder_requirements: defaultdict[Any, int] = defaultdict(int)
    for cart_line in line_rows:
        offer = locked_offers[cart_line.offer_id]
        _validate_product_restrictions(
            offer, address=address, age_confirmed=bool(payload.get("age_confirmed"))
        )
        public = offer_public_payload(offer)
        price = public["price"]
        campaign = None
        if cart_line.fulfillment_mode == CartLine.FulfillmentMode.PREORDER:
            campaign = (
                PreorderCampaign.objects.select_for_update()
                .filter(
                    offer=offer,
                    status=PreorderCampaign.Status.ACTIVE,
                    starts_at__lte=_now(),
                    ends_at__gt=_now(),
                )
                .first()
            )
            compliant, _ = seller_compliance_ready(offer.seller, offer.sku)
            if campaign is None or price is None or not compliant:
                raise CommerceError("preorder_unavailable", "Preorder changed or ended")
            preorder_requirements[campaign.id] += cart_line.quantity
        else:
            stock = locked_stocks.get((offer.warehouse_id, offer.sku_id))
            if not public["purchaseable"] or stock is None:
                raise CommerceError(
                    "offer_changed", "An offer is no longer purchaseable", details=public
                )
            stock_requirements[(offer.warehouse_id, offer.sku_id)] += cart_line.quantity
        current = _price_snapshot(offer)
        if cart_line.selected_snapshot.get("price") != current.get("price"):
            changes.append(
                {
                    "line_id": str(cart_line.id),
                    "type": "price_changed",
                    "before": cart_line.selected_snapshot.get("price"),
                    "after": current.get("price"),
                }
            )
        if cart_line.selected_snapshot.get("lead_time_hours") != current["lead_time_hours"]:
            changes.append(
                {
                    "line_id": str(cart_line.id),
                    "type": "lead_time_changed",
                    "before": cart_line.selected_snapshot.get("lead_time_hours"),
                    "after": current["lead_time_hours"],
                }
            )
        current_lines.append(
            {
                "cart_line": cart_line,
                "offer": offer,
                "price": price,
                "campaign": campaign,
                "is_sample": False,
            }
        )
    for key, quantity in stock_requirements.items():
        stock = locked_stocks.get(key)
        if stock is None or stock.available < quantity:
            raise CommerceError("insufficient_inventory", "Inventory changed before checkout")
    for campaign_id, quantity in preorder_requirements.items():
        campaign = PreorderCampaign.objects.select_for_update().get(pk=campaign_id)
        if campaign.reserved + quantity > campaign.capacity:
            raise CommerceError("preorder_capacity", "Preorder capacity changed")
    if changes and not payload.get("accept_changes"):
        raise CommerceError(
            "checkout_changes_require_acceptance",
            "Price or delivery changes require explicit acceptance",
            details=changes,
        )
    currency = cart.currency
    promotions = _active_promotions(currency, str(payload.get("coupon_code", "")))
    preliminary_subtotal = sum(
        int(item["price"]["sale_minor"]) * item["cart_line"].quantity for item in current_lines
    )
    sample = (
        SampleRule.objects.select_for_update()
        .filter(
            active=True,
            currency=currency,
            minimum_subtotal_minor__lte=preliminary_subtotal,
            starts_at__lte=_now(),
        )
        .filter(Q(ends_at__isnull=True) | Q(ends_at__gt=_now()))
        .select_related("gift_offer__seller", "gift_offer__sku__product", "gift_offer__warehouse")
        .order_by("-minimum_subtotal_minor", "code")
        .first()
    )
    if sample:
        gift_public = offer_public_payload(sample.gift_offer)
        gift_stock = (
            StockItem.objects.select_for_update()
            .filter(warehouse=sample.gift_offer.warehouse, sku=sample.gift_offer.sku)
            .first()
        )
        cart_seller_ids = {str(item["offer"].seller_id) for item in current_lines}
        if (
            gift_public["purchaseable"]
            and gift_stock
            and gift_stock.available >= sample.quantity
            and str(sample.gift_offer.seller_id) in cart_seller_ids
        ):
            current_lines.append(
                {
                    "cart_line": None,
                    "offer": sample.gift_offer,
                    "price": gift_public["price"],
                    "campaign": None,
                    "is_sample": True,
                    "sample_quantity": sample.quantity,
                }
            )
            locked_stocks[(gift_stock.warehouse_id, gift_stock.sku_id)] = gift_stock
            stock_requirements[(gift_stock.warehouse_id, gift_stock.sku_id)] += sample.quantity
    computed: list[dict[str, Any]] = []
    promotion_amounts: defaultdict[Any, int] = defaultdict(int)
    seller_quantities: defaultdict[str, int] = defaultdict(int)
    seller_subtotals: defaultdict[str, int] = defaultdict(int)
    subtotal = item_discount_total = tax_total = 0
    for position, item in enumerate(current_lines):
        offer = item["offer"]
        quantity = item.get("sample_quantity") or item["cart_line"].quantity
        unit_sale = 0 if item["is_sample"] else int(item["price"]["sale_minor"])
        unit_list = 0 if item["is_sample"] else int(item["price"]["list_minor"])
        tax = 0 if item["is_sample"] else int(item["price"]["tax_minor"]) * quantity
        base = unit_sale * quantity
        applicable = [
            promo
            for promo in promotions
            if promo.scope == Promotion.Scope.ITEM
            and _promotion_matches(
                promo,
                user=actor,
                seller_id=str(offer.seller_id),
                sku=offer.sku,
                subtotal=base,
                channel="storefront",
            )
        ]
        cart_line = item["cart_line"]
        bundle_discount = 0
        if cart_line and cart_line.bundle_id:
            bundle_discount = base * cart_line.bundle.discount_bps // 10000
        discount = bundle_discount
        promotion_allocations: list[tuple[Promotion, int]] = []
        used: list[Promotion] = []
        for promo in applicable:
            value = _discount(
                promo,
                max(base - discount, 0),
                pending_budget_minor=promotion_amounts[promo.id],
            )
            if value:
                discount += value
                used.append(promo)
                promotion_allocations.append((promo, value))
                promotion_amounts[promo.id] += value
            if not promo.stackable:
                break
        discount = min(discount, base)
        subtotal += base
        item_discount_total += discount
        tax_total += tax
        seller_id = str(offer.seller_id)
        seller_quantities[seller_id] += quantity
        seller_subtotals[seller_id] += base - discount
        computed.append(
            {
                **item,
                "position": position,
                "quantity": quantity,
                "unit_sale": unit_sale,
                "unit_list": unit_list,
                "base": base,
                "item_discount": discount,
                "bundle_discount": bundle_discount,
                "order_discount": 0,
                "tax": tax,
                "promotions": used,
                "promotion_allocations": promotion_allocations,
            }
        )
    order_base = subtotal - item_discount_total
    order_promos = [
        promo
        for promo in promotions
        if promo.scope == Promotion.Scope.ORDER
        and _promotion_matches(promo, user=actor, subtotal=order_base, channel="storefront")
    ]
    order_discount = 0
    order_used: list[Promotion] = []
    order_allocations: list[tuple[Promotion, int]] = []
    for promo in order_promos:
        amount = _discount(
            promo,
            max(order_base - order_discount, 0),
            pending_budget_minor=promotion_amounts[promo.id],
        )
        if amount:
            order_discount += amount
            order_used.append(promo)
            order_allocations.append((promo, amount))
            promotion_amounts[promo.id] += amount
        if not promo.stackable:
            break
    order_discount = min(order_discount, order_base)
    allocations = _allocate(
        order_discount,
        [(str(item["position"]), item["base"] - item["item_discount"]) for item in computed],
    )
    for item in computed:
        item["order_discount"] = allocations[str(item["position"])]
    shipping_selection, shipping_total = _chosen_shipping(
        cart=cart,
        address=address,
        choices=dict(payload.get("shipping_selections", {})),
        seller_quantities=seller_quantities,
        seller_subtotals=seller_subtotals,
    )
    shipping_promos = [
        promo
        for promo in promotions
        if promo.scope == Promotion.Scope.SHIPPING
        and _promotion_matches(promo, user=actor, subtotal=order_base, channel="storefront")
    ]
    shipping_discount = 0
    shipping_used: list[Promotion] = []
    shipping_promotion_allocations: list[tuple[Promotion, int]] = []
    for promo in shipping_promos:
        amount = _discount(
            promo,
            max(shipping_total - shipping_discount, 0),
            pending_budget_minor=promotion_amounts[promo.id],
        )
        if amount:
            shipping_discount += amount
            shipping_used.append(promo)
            shipping_promotion_allocations.append((promo, amount))
            promotion_amounts[promo.id] += amount
        if not promo.stackable:
            break
    shipping_discount = min(shipping_discount, shipping_total)
    wrap = None
    wrap_minor = 0
    gift = payload.get("gift") or {}
    if gift.get("wrap_option_id"):
        wrap = GiftWrapOption.objects.filter(
            pk=gift["wrap_option_id"], active=True, currency=currency
        ).first()
        if wrap is None:
            raise CommerceError("gift_wrap_invalid", "Gift wrap option is unavailable")
        wrap_minor = wrap.amount_minor
    total = (
        subtotal
        - item_discount_total
        - order_discount
        + shipping_total
        - shipping_discount
        + tax_total
        + wrap_minor
    )
    checkout = CheckoutSession(
        cart=cart,
        user=actor if getattr(actor, "is_authenticated", False) else None,
        currency=currency,
        idempotency_key=idempotency_key,
        request_hash=digest,
        country_code=str(address["country_code"]).upper(),
        region_code=str(address.get("region_code", "")),
        city=str(address["city"]),
        shipping_selections=shipping_selection,
        change_set=changes,
        changes_accepted=bool(payload.get("accept_changes")),
        subtotal_minor=subtotal,
        item_discount_minor=item_discount_total,
        order_discount_minor=order_discount,
        shipping_minor=shipping_total,
        shipping_discount_minor=shipping_discount,
        tax_minor=tax_total,
        gift_wrap_minor=wrap_minor,
        total_minor=total,
        expires_at=_now() + timedelta(minutes=settings.CHECKOUT_RESERVATION_MINUTES),
    )
    checkout.set_address(address)
    checkout.save()
    line_models: list[CheckoutLine] = []
    gross_shipping_by_seller = {
        seller_id: value["amount_minor"] for seller_id, value in shipping_selection.items()
    }
    shipping_discount_by_seller = _allocate(
        shipping_discount,
        sorted(gross_shipping_by_seller.items()),
    )
    seller_line_weights: defaultdict[str, list[tuple[str, int]]] = defaultdict(list)
    for item in computed:
        seller_line_weights[str(item["offer"].seller_id)].append(
            (str(item["position"]), item["base"] - item["item_discount"] - item["order_discount"])
        )
    gross_shipping_allocations: dict[str, int] = {}
    shipping_discount_allocations: dict[str, int] = {}
    for seller_id, weighted in seller_line_weights.items():
        gross_shipping_allocations.update(
            _allocate(gross_shipping_by_seller.get(seller_id, 0), weighted)
        )
        shipping_discount_allocations.update(
            _allocate(shipping_discount_by_seller.get(seller_id, 0), weighted)
        )
    for item in computed:
        offer = item["offer"]
        line_key = str(item["position"])
        gross_shipping_share = gross_shipping_allocations.get(line_key, 0)
        shipping_discount_share = shipping_discount_allocations.get(line_key, 0)
        shipping_share = gross_shipping_share - shipping_discount_share
        line_total = (
            item["base"]
            - item["item_discount"]
            - item["order_discount"]
            + item["tax"]
            + shipping_share
        )
        component_data = [
            {"kind": "base", "amount_minor": item["base"], "code": "offer_sale_price"},
            {
                "kind": "item_discount",
                "amount_minor": -item["item_discount"],
                "code": "+".join(
                    [
                        *[promo.code for promo in item["promotions"]],
                        *(
                            [f"bundle:{item['cart_line'].bundle.code}"]
                            if item["bundle_discount"]
                            else []
                        ),
                    ]
                )
                or "none",
            },
            {
                "kind": "order_discount",
                "amount_minor": -item["order_discount"],
                "code": "+".join(promo.code for promo in order_used) or "none",
            },
            {"kind": "tax", "amount_minor": item["tax"], "code": "offer_tax_snapshot"},
            {
                "kind": "shipping",
                "amount_minor": gross_shipping_share,
                "code": "seller_shipping",
            },
            {
                "kind": "shipping_discount",
                "amount_minor": -shipping_discount_share,
                "code": "+".join(promo.code for promo in shipping_used) or "none",
            },
        ]
        model = CheckoutLine.objects.create(
            checkout=checkout,
            cart_line=item["cart_line"],
            offer=offer,
            seller=offer.seller,
            warehouse=offer.warehouse,
            sku=offer.sku,
            quantity=item["quantity"],
            is_sample=item["is_sample"],
            fulfillment_mode=(
                item["cart_line"].fulfillment_mode if item["cart_line"] else "regular"
            ),
            preorder_campaign=item["campaign"],
            unit_list_minor=item["unit_list"],
            unit_sale_minor=item["unit_sale"],
            item_discount_minor=item["item_discount"],
            order_discount_minor=item["order_discount"],
            tax_minor=item["tax"],
            shipping_share_minor=shipping_share,
            total_minor=line_total,
            product_snapshot=_product_snapshot(offer),
            offer_snapshot=_price_snapshot(offer),
            price_components=component_data,
        )
        line_models.append(model)
        for component in component_data:
            PriceComponent.objects.create(
                checkout=checkout,
                line=model,
                kind=component["kind"],
                code=component["code"],
                amount_minor=component["amount_minor"],
                currency=currency,
                rule_version=checkout.calculation_version,
                explanation=component["code"],
            )
    if wrap_minor:
        PriceComponent.objects.create(
            checkout=checkout,
            kind=PriceComponent.Kind.GIFT_WRAP,
            code=wrap.code if wrap else "gift_wrap",
            amount_minor=wrap_minor,
            currency=currency,
            rule_version=checkout.calculation_version,
            explanation="Selected gift wrap",
        )
    for key, quantity in stock_requirements.items():
        stock = locked_stocks[key]
        if stock.available < quantity:
            raise CommerceError("insufficient_inventory", "The last inventory unit was taken")
        reservation = InventoryReservation.objects.create(
            checkout=checkout,
            stock_item=stock,
            quantity=quantity,
            expires_at=checkout.expires_at,
            idempotency_key=f"checkout-reserve:{checkout.id}:{stock.id}",
        )
        _inventory_event(
            stock=stock,
            actor=actor,
            event_type=InventoryJournal.EventType.RESERVATION,
            reserved_delta=quantity,
            on_hand_delta=0,
            reference_type="checkout",
            reference_id=str(checkout.id),
            idempotency_key=reservation.idempotency_key,
        )
    for campaign_id, quantity in preorder_requirements.items():
        campaign = PreorderCampaign.objects.select_for_update().get(pk=campaign_id)
        campaign.reserved += quantity
        campaign.save(update_fields=("reserved", "updated_at"))
        PreorderReservation.objects.create(
            checkout=checkout,
            campaign=campaign,
            quantity=quantity,
            expires_at=checkout.expires_at,
        )
    used_promotions = {promo.id: promo for item in computed for promo in item["promotions"]}
    used_promotions.update({promo.id: promo for promo in order_used + shipping_used})
    for promotion, amount in order_allocations + shipping_promotion_allocations:
        assert promotion_amounts[promotion.id] >= amount
    for promotion_id, promotion in used_promotions.items():
        amount = promotion_amounts[promotion_id]
        PromotionRedemption.objects.create(
            promotion=promotion,
            checkout=checkout,
            user=actor if getattr(actor, "is_authenticated", False) else None,
            amount_minor=amount,
        )
        promotion.consumed_budget_minor += amount
        promotion.save(update_fields=("consumed_budget_minor", "updated_at"))
    if gift:
        instruction = GiftInstruction(
            checkout=checkout,
            wrap_option=wrap,
            hide_price=gift.get("hide_price", True),
        )
        instruction.set_private(str(gift.get("recipient", "")), str(gift.get("message", ""))[:500])
        instruction.save()
    CheckoutEvent.objects.create(
        checkout=checkout,
        event_type="quoted",
        actor=actor if getattr(actor, "is_authenticated", False) else None,
        metadata={"line_count": len(line_models), "changes": changes},
    )
    enqueue_event(
        event_type="checkout.quoted",
        aggregate_type="checkout",
        aggregate_id=str(checkout.id),
        deduplication_key=f"checkout-quoted:{checkout.id}:v{checkout.quote_version}",
        payload={"checkout_id": str(checkout.id), "total_minor": total, "currency": currency},
    )
    return checkout


def checkout_payload(checkout: CheckoutSession, *, include_private: bool = False) -> dict[str, Any]:
    payload = {
        "id": str(checkout.id),
        "cart_id": str(checkout.cart_id),
        "status": checkout.status,
        "currency": checkout.currency,
        "quote_version": checkout.quote_version,
        "calculation_version": checkout.calculation_version,
        "expires_at": checkout.expires_at,
        "changes": checkout.change_set,
        "changes_accepted": checkout.changes_accepted,
        "shipping_selections": checkout.shipping_selections,
        "totals": {
            "subtotal_minor": checkout.subtotal_minor,
            "item_discount_minor": checkout.item_discount_minor,
            "order_discount_minor": checkout.order_discount_minor,
            "shipping_minor": checkout.shipping_minor,
            "shipping_discount_minor": checkout.shipping_discount_minor,
            "tax_minor": checkout.tax_minor,
            "gift_wrap_minor": checkout.gift_wrap_minor,
            "total_minor": checkout.total_minor,
        },
        "lines": [
            {
                "id": str(line.id),
                "offer_id": str(line.offer_id),
                "seller_id": str(line.seller_id),
                "quantity": line.quantity,
                "is_sample": line.is_sample,
                "fulfillment_mode": line.fulfillment_mode,
                "product": line.product_snapshot,
                "price_components": line.price_components,
                "total_minor": line.total_minor,
            }
            for line in checkout.lines.all()
        ],
        "consents": [
            {
                "purpose": item.purpose,
                "document_version": item.document_version,
                "content_hash": item.content_hash,
                "granted_at": item.granted_at,
            }
            for item in checkout.consents.all()
        ],
    }
    if include_private:
        payload["address"] = checkout.address()
        if hasattr(checkout, "gift_instruction"):
            payload["gift"] = checkout.gift_instruction.private()
    else:
        payload["destination"] = {
            "country_code": checkout.country_code,
            "region_code": checkout.region_code,
            "city": checkout.city,
        }
    return payload


def checkout_documents() -> list[dict[str, str]]:
    return [
        {
            "purpose": "terms_of_sale",
            "version": settings.CHECKOUT_TERMS_VERSION,
            "content_hash": settings.CHECKOUT_TERMS_SHA256,
            "url": "/legal/terms-of-sale",
        },
        {
            "purpose": "privacy",
            "version": settings.CHECKOUT_PRIVACY_VERSION,
            "content_hash": settings.CHECKOUT_PRIVACY_SHA256,
            "url": "/legal/privacy",
        },
        {
            "purpose": "return_policy",
            "version": settings.CHECKOUT_RETURN_POLICY_VERSION,
            "content_hash": settings.CHECKOUT_RETURN_POLICY_SHA256,
            "url": "/legal/return-policy",
        },
    ]


@transaction.atomic
def confirm_checkout(
    *, checkout: CheckoutSession, actor: Any, accepted_documents: list[dict[str, str]]
) -> CheckoutSession:
    checkout = CheckoutSession.objects.select_for_update().get(pk=checkout.pk)
    if checkout.status == CheckoutSession.Status.PAYMENT_PENDING:
        return checkout
    if checkout.status != CheckoutSession.Status.QUOTED or checkout.expires_at <= _now():
        if checkout.expires_at <= _now():
            _expire_checkout_locked(checkout, actor=actor)
        raise CommerceError("checkout_expired", "Checkout quote is no longer confirmable")
    expected = {item["purpose"]: item for item in checkout_documents()}
    actual = {item["purpose"]: item for item in accepted_documents}
    if set(actual) != set(expected):
        raise CommerceError("checkout_consent_required", "Every checkout document is required")
    for purpose, document in expected.items():
        value = actual[purpose]
        if (
            value.get("version") != document["version"]
            or value.get("content_hash") != document["content_hash"]
        ):
            raise CommerceError("checkout_consent_version", "Checkout document version changed")
        CheckoutConsent.objects.create(
            checkout=checkout,
            purpose=purpose,
            document_version=document["version"],
            content_hash=document["content_hash"],
            granted_at=_now(),
            evidence={"source": "explicit_checkout_confirmation"},
        )
    checkout.status = CheckoutSession.Status.PAYMENT_PENDING
    checkout.confirmed_at = _now()
    checkout.save(update_fields=("status", "confirmed_at", "updated_at"))
    CheckoutEvent.objects.create(
        checkout=checkout,
        event_type="confirmed",
        actor=actor if getattr(actor, "is_authenticated", False) else None,
        reason="Explicit consent and total confirmation",
    )
    return checkout


def sandbox_signature(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hmac.new(
        settings.SANDBOX_PAYMENT_SECRET.encode(), canonical.encode(), hashlib.sha256
    ).hexdigest()


@transaction.atomic
def create_payment_intent(
    *, checkout: CheckoutSession, actor: Any, provider: str, idempotency_key: str
) -> tuple[PaymentIntent, str]:
    checkout = CheckoutSession.objects.select_for_update().get(pk=checkout.pk)
    payload = {
        "checkout_id": str(checkout.id),
        "provider": provider,
        "amount_minor": checkout.total_minor,
        "currency": checkout.currency,
    }
    digest = request_hash(payload)
    existing = PaymentIntent.objects.filter(
        checkout=checkout, idempotency_key=idempotency_key
    ).first()
    if existing:
        if existing.request_hash != digest:
            raise CommerceError("idempotency_conflict", "Payment key was reused with new data")
        attempt = existing.attempts.order_by("-sequence").first()
        assert attempt is not None
        return existing, payment_attempt_token(attempt.id) if provider == "sandbox" else ""
    if provider == "sandbox":
        if not settings.ALLOW_SANDBOX_PAYMENT:
            raise CommerceError("payment_provider_unavailable", "Payment provider is unavailable")
    elif provider == "zarinpal":
        from commerce.models import PaymentProviderConfig

        if not PaymentProviderConfig.objects.filter(code="zarinpal", enabled=True).exists():
            raise CommerceError("payment_provider_unavailable", "Zarinpal is disabled")
    else:
        raise CommerceError("payment_provider_unavailable", "Payment provider is unavailable")
    if checkout.status != CheckoutSession.Status.PAYMENT_PENDING or checkout.expires_at <= _now():
        raise CommerceError("checkout_not_payable", "Checkout is not payable")
    intent = PaymentIntent.objects.create(
        public_reference=human_reference("PAY", checkout.id, 14),
        checkout=checkout,
        user=actor if getattr(actor, "is_authenticated", False) else None,
        provider=provider,
        amount_minor=checkout.total_minor,
        currency=checkout.currency,
        status=PaymentIntent.Status.PENDING,
        idempotency_key=idempotency_key,
        request_hash=digest,
        expires_at=checkout.expires_at,
    )
    attempt = PaymentAttempt.objects.create(
        intent=intent,
        sequence=1,
        provider_reference=human_reference(
            "SBX" if provider == "sandbox" else "ZRP", intent.id, 16
        ),
        public_token_hash=stable_hash(
            str(intent.id), purpose=f"{provider}-attempt-placeholder"
        ),
        status=PaymentAttempt.Status.REDIRECTED,
    )
    token = ""
    if provider == "sandbox":
        token = payment_attempt_token(attempt.id)
        attempt.public_token_hash = stable_hash(token, purpose="sandbox-attempt-token")
        attempt.save(update_fields=("public_token_hash",))
    else:
        from commerce.extensions import request_zarinpal

        authority, _ = request_zarinpal(intent=intent)
        attempt.provider_reference = authority
        attempt.public_token_hash = stable_hash(authority, purpose="zarinpal-authority")
        attempt.save(update_fields=("provider_reference", "public_token_hash"))
    enqueue_event(
        event_type="payment.intent.created",
        aggregate_type="payment_intent",
        aggregate_id=str(intent.id),
        deduplication_key=f"payment-intent-created:{intent.id}",
        payload={"payment_reference": intent.public_reference, "amount_minor": intent.amount_minor},
    )
    return intent, token


def payment_payload(intent: PaymentIntent, attempt_token: str | None = None) -> dict[str, Any]:
    attempt = intent.attempts.order_by("-sequence").first()
    return {
        "id": str(intent.id),
        "public_reference": intent.public_reference,
        "checkout_id": str(intent.checkout_id),
        "status": intent.status,
        "provider": intent.provider,
        "amount_minor": intent.amount_minor,
        "currency": intent.currency,
        "expires_at": intent.expires_at,
        "attempt": (
            {
                "provider_reference": attempt.provider_reference,
                "status": attempt.status,
                "redirect_url": (
                    f"/payments/sandbox?token={attempt_token}"
                    if intent.provider == "sandbox" and attempt_token
                    else (
                        f"{str(getattr(settings, 'ZARINPAL_GATEWAY_URL', '')).rstrip('/')}/"
                        f"{attempt.provider_reference}"
                        if intent.provider == "zarinpal"
                        else None
                    )
                ),
            }
            if attempt
            else None
        ),
        "order_public_number": (intent.order.public_number if intent.order is not None else None),
    }


def _consume_checkout(checkout: CheckoutSession, *, actor: Any = None) -> None:
    for reservation in checkout.inventory_reservations.select_related("stock_item").filter(
        status=InventoryReservation.Status.ACTIVE
    ):
        stock = StockItem.objects.select_for_update().get(pk=reservation.stock_item_id)
        _inventory_event(
            stock=stock,
            actor=actor,
            event_type=InventoryJournal.EventType.CONSUME,
            reserved_delta=-reservation.quantity,
            on_hand_delta=-reservation.quantity,
            reference_type="checkout",
            reference_id=str(checkout.id),
            idempotency_key=f"checkout-consume:{reservation.id}",
        )
        reservation.status = InventoryReservation.Status.CONSUMED
        reservation.consumed_at = _now()
        reservation.save(update_fields=("status", "consumed_at", "updated_at"))
    checkout.preorder_reservations.filter(status="active").update(status="consumed")


def _order_totals_snapshot(checkout: CheckoutSession) -> dict[str, Any]:
    return {
        "calculation_version": checkout.calculation_version,
        "quote_version": checkout.quote_version,
        "subtotal_minor": checkout.subtotal_minor,
        "discount_minor": (
            checkout.item_discount_minor
            + checkout.order_discount_minor
            + checkout.shipping_discount_minor
        ),
        "shipping_minor": checkout.shipping_minor,
        "tax_minor": checkout.tax_minor,
        "gift_wrap_minor": checkout.gift_wrap_minor,
        "total_minor": checkout.total_minor,
        "currency": checkout.currency,
    }


def _create_order(
    checkout: CheckoutSession,
    *,
    actor: Any = None,
    transition_reason: str = "Verified payment captured",
    transition_channel: str = "payment_webhook",
) -> Order:
    existing = Order.objects.filter(checkout=checkout).first()
    if existing:
        return existing
    _consume_checkout(checkout, actor=actor)
    totals = _order_totals_snapshot(checkout)
    order = Order(
        public_number=human_reference("ARY", checkout.id, 14),
        checkout=checkout,
        user=checkout.user,
        guest_access_hash=checkout.cart.guest_token_hash or "",
        currency=checkout.currency,
        subtotal_minor=checkout.subtotal_minor,
        discount_minor=totals["discount_minor"],
        shipping_minor=checkout.shipping_minor - checkout.shipping_discount_minor,
        tax_minor=checkout.tax_minor,
        total_minor=checkout.total_minor,
        totals_snapshot=totals,
        address_snapshot_encrypted=checkout.address_encrypted,
        placed_at=_now(),
    )
    order.save()
    OrderTransition.objects.create(
        order=order,
        from_state="",
        to_state=Order.Status.CONFIRMED,
        actor=actor if getattr(actor, "is_authenticated", False) else None,
        reason=transition_reason,
        channel=transition_channel,
    )
    by_seller: defaultdict[Any, list[CheckoutLine]] = defaultdict(list)
    for line in checkout.lines.select_related("seller", "offer", "sku"):
        by_seller[line.seller_id].append(line)
    seller_groups = sorted(by_seller.items(), key=lambda item: str(item[0]))
    for position, (seller_id, lines) in enumerate(seller_groups, 1):
        seller = lines[0].seller
        subtotal = sum(item.unit_sale_minor * item.quantity for item in lines)
        discount = sum(item.item_discount_minor + item.order_discount_minor for item in lines)
        shipping = sum(item.shipping_share_minor for item in lines)
        tax = sum(item.tax_minor for item in lines)
        total = sum(item.total_minor for item in lines)
        selection = checkout.shipping_selections[str(seller_id)]
        seller_order = SellerOrder.objects.create(
            public_number=f"{order.public_number}-S{position}",
            order=order,
            seller=seller,
            currency=checkout.currency,
            subtotal_minor=subtotal,
            discount_minor=discount,
            shipping_minor=shipping,
            tax_minor=tax,
            total_minor=total,
            totals_snapshot={
                "subtotal_minor": subtotal,
                "discount_minor": discount,
                "shipping_minor": shipping,
                "tax_minor": tax,
                "total_minor": total,
            },
            shipping_snapshot=selection,
            dispatch_due_at=_now()
            + timedelta(hours=max(line.offer.lead_time_hours for line in lines)),
        )
        OrderTransition.objects.create(
            seller_order=seller_order,
            from_state="",
            to_state=SellerOrder.Status.AWAITING_FULFILLMENT,
            actor=actor if getattr(actor, "is_authenticated", False) else None,
            reason="Seller order split from captured parent order",
            channel="system",
        )
        for line in lines:
            OrderLine.objects.create(
                seller_order=seller_order,
                checkout_line=line,
                offer=line.offer,
                sku=line.sku,
                quantity=line.quantity,
                product_snapshot=line.product_snapshot,
                offer_snapshot=line.offer_snapshot,
                price_components=line.price_components,
                total_minor=line.total_minor,
                is_sample=line.is_sample,
                fulfillment_mode=line.fulfillment_mode,
            )
        if selection["kind"] == "pickup":
            point = PickupPoint.objects.get(pk=selection["pickup_point"]["id"])
            ready_token = secrets.token_urlsafe(12)
            PickupReservation.objects.create(
                seller_order=seller_order,
                pickup_point=point,
                slot_start=_now() + timedelta(hours=1),
                slot_end=_now() + timedelta(hours=point.hold_hours),
                ready_code_hash=stable_hash(ready_token, purpose="pickup-ready-code"),
                hold_until=_now() + timedelta(hours=point.hold_hours),
            )
    invoice_payload = {
        "order": order.public_number,
        "totals": totals,
        "sellers": [
            {
                "number": item.public_number,
                "seller": item.seller.display_name,
                **item.totals_snapshot,
            }
            for item in order.seller_orders.select_related("seller")
        ],
    }
    Invoice.objects.create(
        number=human_reference("INV", order.id, 14),
        order=order,
        currency=order.currency,
        seller_breakdown=invoice_payload["sellers"],
        totals_snapshot=totals,
        content_hash=request_hash(invoice_payload),
    )
    if hasattr(checkout, "gift_instruction"):
        gift_payload = {
            "order": order.public_number,
            "products": [line.product_snapshot for line in checkout.lines.all()],
            "hide_prices": checkout.gift_instruction.hide_price,
        }
        GiftReceipt.objects.create(
            number=human_reference("GFT", order.id, 14),
            order=order,
            hides_prices=checkout.gift_instruction.hide_price,
            content_hash=request_hash(gift_payload),
        )
    checkout.status = CheckoutSession.Status.COMPLETED
    checkout.save(update_fields=("status", "updated_at"))
    checkout.cart.status = Cart.Status.CONVERTED
    checkout.cart.save(update_fields=("status", "updated_at"))
    checkout.promotionredemption_set.filter(status="reserved").update(
        status="consumed", order=order
    )
    CheckoutEvent.objects.create(
        checkout=checkout,
        event_type="completed",
        actor=actor if getattr(actor, "is_authenticated", False) else None,
        reason="Payment captured and order formed",
    )
    enqueue_event(
        event_type="order.created",
        aggregate_type="order",
        aggregate_id=str(order.id),
        deduplication_key=f"order-created:{order.id}",
        payload={"public_number": order.public_number, "seller_order_count": len(by_seller)},
    )
    return order


@transaction.atomic
def process_payment_webhook(
    *, provider: str, payload: dict[str, Any], signature: str
) -> tuple[WebhookInbox, PaymentIntent | None, bool]:
    external_event_id = str(payload.get("event_id", ""))[:160]
    if not external_event_id:
        raise CommerceError("webhook_event_id", "Provider event ID is required")
    if provider != "sandbox":
        raise CommerceError("webhook_provider", "Unsupported payment webhook provider")
    digest = request_hash(payload)
    valid_signature = hmac.compare_digest(signature, sandbox_signature(payload))
    existing = WebhookInbox.objects.filter(
        provider=provider, external_event_id=external_event_id
    ).first()
    if existing:
        if existing.payload_checksum != digest:
            raise CommerceError("webhook_replay_conflict", "Provider event payload changed")
        intent = PaymentIntent.objects.filter(
            attempts__provider_reference=payload.get("provider_reference")
        ).first()
        return existing, intent, True
    inbox = WebhookInbox.objects.create(
        provider=provider,
        external_event_id=external_event_id,
        signature_status="valid" if valid_signature else "invalid",
        payload_checksum=digest,
        payload_redacted=redact(payload),
        status=WebhookInbox.Status.RECEIVED,
    )
    if not valid_signature:
        inbox.status = WebhookInbox.Status.REJECTED
        inbox.error_code = "invalid_signature"
        inbox.processed_at = _now()
        inbox.save(update_fields=("status", "error_code", "processed_at"))
        return inbox, None, False
    attempt = (
        PaymentAttempt.objects.select_for_update()
        .select_related("intent__checkout")
        .filter(provider_reference=payload.get("provider_reference"))
        .first()
    )
    if attempt is None:
        inbox.status = WebhookInbox.Status.FAILED
        inbox.error_code = "attempt_not_found"
        inbox.processed_at = _now()
        inbox.save(update_fields=("status", "error_code", "processed_at"))
        return inbox, None, False
    intent = (
        PaymentIntent.objects.select_for_update()
        .select_related("checkout")
        .get(pk=attempt.intent_id)
    )
    if (
        int(payload.get("amount_minor", -1)) != intent.amount_minor
        or payload.get("currency") != intent.currency
    ):
        inbox.status = WebhookInbox.Status.REJECTED
        inbox.error_code = "amount_or_currency_mismatch"
        inbox.processed_at = _now()
        inbox.save(update_fields=("status", "error_code", "processed_at"))
        return inbox, intent, False
    provider_status = str(payload.get("status", "unknown"))
    if intent.status == PaymentIntent.Status.CAPTURED:
        inbox.status = WebhookInbox.Status.PROCESSED
        inbox.processed_at = _now()
        inbox.save(update_fields=("status", "processed_at"))
        return inbox, intent, True
    if provider_status == "captured":
        if intent.checkout.expires_at <= _now():
            intent.status = PaymentIntent.Status.UNKNOWN
            intent.failure_code = "capture_after_reservation_expiry"
            expired_checkout = CheckoutSession.objects.select_for_update().get(
                pk=intent.checkout_id
            )
            _expire_checkout_locked(expired_checkout)
        else:
            order = _create_order(intent.checkout)
            intent.order = order
            intent.status = PaymentIntent.Status.CAPTURED
            intent.captured_at = _now()
            attempt.status = PaymentAttempt.Status.VERIFIED
            attempt.verified_at = _now()
            attempt.save(update_fields=("status", "verified_at"))
    elif provider_status in {"failed", "cancelled"}:
        intent.status = (
            PaymentIntent.Status.FAILED
            if provider_status == "failed"
            else PaymentIntent.Status.CANCELLED
        )
        intent.failure_code = str(payload.get("failure_code", provider_status))[:80]
        attempt.status = PaymentAttempt.Status.FAILED
        attempt.failure_code = intent.failure_code
        attempt.verified_at = _now()
        attempt.save(update_fields=("status", "failure_code", "verified_at"))
        checkout = CheckoutSession.objects.select_for_update().get(pk=intent.checkout_id)
        _expire_checkout_locked(checkout)
    elif provider_status == "authorized":
        intent.status = PaymentIntent.Status.AUTHORIZED
        attempt.status = PaymentAttempt.Status.VERIFIED
        attempt.verified_at = _now()
        attempt.save(update_fields=("status", "verified_at"))
    elif provider_status == "pending":
        intent.status = PaymentIntent.Status.PENDING
        attempt.status = PaymentAttempt.Status.PENDING
        attempt.save(update_fields=("status",))
    else:
        intent.status = PaymentIntent.Status.UNKNOWN
        intent.failure_code = "unknown_provider_status"
    intent.lock_version += 1
    intent.save()
    inbox.status = WebhookInbox.Status.PROCESSED
    inbox.processed_at = _now()
    inbox.save(update_fields=("status", "processed_at"))
    enqueue_event(
        event_type=f"payment.{intent.status}",
        aggregate_type="payment_intent",
        aggregate_id=str(intent.id),
        deduplication_key=f"payment-webhook:{provider}:{external_event_id}",
        payload={"payment_reference": intent.public_reference, "status": intent.status},
    )
    return inbox, intent, False


def simulate_sandbox_payment(*, attempt_token: str, outcome: str) -> PaymentIntent:
    if not settings.ALLOW_SANDBOX_PAYMENT:
        raise CommerceError("sandbox_disabled", "Sandbox payment is disabled")
    attempt = (
        PaymentAttempt.objects.select_related("intent")
        .filter(public_token_hash=stable_hash(attempt_token, purpose="sandbox-attempt-token"))
        .first()
    )
    if attempt is None or not hmac.compare_digest(attempt_token, payment_attempt_token(attempt.id)):
        raise CommerceError("sandbox_token_invalid", "Sandbox payment token is invalid")
    if outcome not in {"captured", "failed", "pending", "unknown"}:
        raise CommerceError("sandbox_outcome", "Unsupported sandbox outcome")
    intent = attempt.intent
    payload = {
        "event_id": f"sandbox-{attempt.id}-{outcome}",
        "provider_reference": attempt.provider_reference,
        "status": outcome,
        "amount_minor": intent.amount_minor,
        "currency": intent.currency,
        "occurred_at": attempt.requested_at.isoformat(),
    }
    _, processed, _ = process_payment_webhook(
        provider="sandbox", payload=payload, signature=sandbox_signature(payload)
    )
    assert processed is not None
    return processed


def order_payload(order: Order, *, seller: Seller | None = None) -> dict[str, Any]:
    seller_orders = order.seller_orders.select_related("seller").prefetch_related(
        "lines", "transitions"
    )
    if seller is not None:
        seller_orders = seller_orders.filter(seller=seller)
    return {
        "id": str(order.id),
        "public_number": order.public_number,
        "status": order.status,
        "currency": order.currency,
        "placed_at": order.placed_at,
        "totals": order.totals_snapshot,
        "invoice": {
            "number": order.invoice.number,
            "status": order.invoice.status,
            "content_hash": order.invoice.content_hash,
        },
        "gift_receipt": (
            {
                "number": order.gift_receipt.number,
                "hides_prices": order.gift_receipt.hides_prices,
                "content_hash": order.gift_receipt.content_hash,
            }
            if hasattr(order, "gift_receipt")
            else None
        ),
        "seller_orders": [
            {
                "id": str(item.id),
                "public_number": item.public_number,
                "seller": {"id": str(item.seller_id), "name": item.seller.display_name},
                "status": item.status,
                "totals": item.totals_snapshot,
                "shipping": item.shipping_snapshot,
                "dispatch_due_at": item.dispatch_due_at,
                "lines": [
                    {
                        "id": str(line.id),
                        "quantity": line.quantity,
                        "product": line.product_snapshot,
                        "price_components": line.price_components,
                        "total_minor": line.total_minor,
                        "is_sample": line.is_sample,
                        "fulfillment_mode": line.fulfillment_mode,
                    }
                    for line in item.lines.all()
                ],
                "timeline": [
                    {
                        "from_state": transition.from_state,
                        "to": transition.to_state,
                        "reason": transition.reason,
                        "channel": transition.channel,
                        "occurred_at": transition.occurred_at,
                    }
                    for transition in item.transitions.all()
                ],
            }
            for item in seller_orders
        ],
        "timeline": [
            {
                "from_state": item.from_state,
                "to": item.to_state,
                "reason": item.reason,
                "channel": item.channel,
                "occurred_at": item.occurred_at,
            }
            for item in order.transitions.all()
        ],
        "phase_boundary": "Fulfillment, tracking, returns and refunds are implemented in Phase 6.",
    }


@transaction.atomic
def join_waitlist(*, user: Any, sku: SKU, market: str, consent_id: Any) -> WaitlistEntry:
    consent = user.consents.filter(
        pk=consent_id,
        withdrawn_at__isnull=True,
        document__purpose__in=("personalization", "marketing"),
    ).first()
    if consent is None:
        raise CommerceError("waitlist_consent", "Active notification consent is required")
    entry, _ = WaitlistEntry.objects.update_or_create(
        user=user,
        sku=sku,
        market=market,
        defaults={"consent": consent, "status": WaitlistEntry.Status.WAITING},
    )
    return entry


@transaction.atomic
def reconcile_sandbox(
    *, statement_date: Any, actor: Any = None, rows: list[dict[str, Any]] | None = None
) -> ReconciliationRun:
    run, _ = ReconciliationRun.objects.update_or_create(
        provider="sandbox",
        statement_date=statement_date,
        defaults={"status": ReconciliationRun.Status.RUNNING, "initiated_by": actor},
    )
    run.items.all().delete()
    if rows is None:
        rows = [
            {
                "external_reference": attempt.provider_reference,
                "amount_minor": attempt.intent.amount_minor,
                "currency": attempt.intent.currency,
            }
            for attempt in PaymentAttempt.objects.select_related("intent").filter(
                intent__status=PaymentIntent.Status.CAPTURED,
                intent__captured_at__date=statement_date,
            )
        ]
    expected = PaymentIntent.objects.filter(
        provider="sandbox", status=PaymentIntent.Status.CAPTURED, captured_at__date=statement_date
    )
    by_reference = {
        attempt.provider_reference: attempt.intent
        for attempt in PaymentAttempt.objects.select_related("intent").filter(intent__in=expected)
    }
    matched = variance = matched_total = 0
    for row in rows:
        reference = str(row["external_reference"])
        external = int(row["amount_minor"])
        intent = by_reference.get(reference)
        internal = intent.amount_minor if intent else 0
        difference = external - internal
        is_match = (
            intent is not None and difference == 0 and row.get("currency", "IRR") == intent.currency
        )
        status = "matched" if is_match else "variance"
        if status == "matched":
            matched += 1
            matched_total += internal
        else:
            variance += 1
        ReconciliationItem.objects.create(
            run=run,
            external_reference=reference,
            payment_intent=intent,
            external_amount_minor=external,
            internal_amount_minor=internal,
            variance_minor=difference,
            status=status,
        )
    row_refs = {str(row["external_reference"]) for row in rows}
    for reference, intent in by_reference.items():
        if reference not in row_refs:
            variance += 1
            ReconciliationItem.objects.create(
                run=run,
                external_reference=reference,
                payment_intent=intent,
                external_amount_minor=0,
                internal_amount_minor=intent.amount_minor,
                variance_minor=-intent.amount_minor,
                status="missing_external",
            )
    run.expected_count = expected.count()
    run.matched_count = matched
    run.variance_count = variance
    run.expected_total_minor = sum(expected.values_list("amount_minor", flat=True))
    run.matched_total_minor = matched_total
    run.status = (
        ReconciliationRun.Status.MATCHED if variance == 0 else ReconciliationRun.Status.VARIANCE
    )
    run.completed_at = _now()
    run.save()
    return run


def commerce_dashboard() -> dict[str, Any]:
    now = _now()
    return {
        "active_carts": Cart.objects.filter(status=Cart.Status.ACTIVE, expires_at__gt=now).count(),
        "live_checkouts": CheckoutSession.objects.filter(
            status__in=(CheckoutSession.Status.QUOTED, CheckoutSession.Status.PAYMENT_PENDING),
            expires_at__gt=now,
        ).count(),
        "expired_reservations": InventoryReservation.objects.filter(
            status=InventoryReservation.Status.ACTIVE, expires_at__lte=now
        ).count(),
        "payments": {
            row["status"]: row["count"]
            for row in PaymentIntent.objects.values("status").annotate(count=Count("id"))
        },
        "orders": Order.objects.count(),
        "seller_orders": SellerOrder.objects.count(),
        "webhook_failures": WebhookInbox.objects.filter(
            status__in=(WebhookInbox.Status.REJECTED, WebhookInbox.Status.FAILED)
        ).count(),
        "reconciliation_variances": ReconciliationRun.objects.filter(
            status=ReconciliationRun.Status.VARIANCE
        ).count(),
    }
