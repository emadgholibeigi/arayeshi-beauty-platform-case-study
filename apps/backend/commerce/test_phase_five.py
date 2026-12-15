from __future__ import annotations

import uuid
from datetime import timedelta

from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from commerce.models import (
    Cart,
    CheckoutSession,
    GiftWrapOption,
    InventoryReservation,
    Order,
    PaymentIntent,
    Promotion,
    ReconciliationRun,
    SampleRule,
    WebhookInbox,
)
from commerce.services import (
    CommerceError,
    add_cart_line,
    checkout_documents,
    create_checkout,
    create_or_get_cart,
    create_payment_intent,
    expire_reservations,
    merge_guest_cart,
    order_payload,
    process_payment_webhook,
    reconcile_sandbox,
    sandbox_signature,
    simulate_sandbox_payment,
)
from iam.models import Identity, User
from marketplace.models import Offer, OfferPrice, StockItem
from marketplace.services import offer_public_payload


class PhaseFiveCommerceTests(TestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        call_command("seed_phase_one", verbosity=0)
        call_command("seed_phase_two", with_demo=True, verbosity=0)
        call_command("seed_phase_three", with_demo=True, verbosity=0)
        call_command("seed_phase_four", with_demo=True, verbosity=0)
        call_command("seed_phase_five", with_demo=True, verbosity=0)

    def setUp(self) -> None:
        self.offers = list(
            Offer.objects.filter(status=Offer.Status.ACTIVE)
            .select_related("seller", "sku", "warehouse")
            .order_by("seller__slug")
        )
        self.assertEqual(len(self.offers), 2)

    @staticmethod
    def address() -> dict[str, str]:
        return {
            "country_code": "IR",
            "region_code": "TEH",
            "city": "تهران",
            "postal_code": "0000000000",
            "line1": "نشانی ساختگی آزمون",
            "line2": "",
            "recipient_name": "کاربر ساختگی",
            "phone": "00000000000",
        }

    def cart_with_offers(self, offers: list[Offer] | None = None) -> tuple[Cart, str]:
        cart, token = create_or_get_cart()
        assert token is not None
        for offer in offers or self.offers:
            add_cart_line(cart=cart, offer_id=offer.id, quantity=1)
        cart.refresh_from_db()
        return cart, token

    def quote(
        self,
        *,
        offers: list[Offer] | None = None,
        coupon_code: str = "",
        gift: dict[str, object] | None = None,
    ) -> tuple[CheckoutSession, str]:
        cart, token = self.cart_with_offers(offers)
        checkout = create_checkout(
            cart=cart,
            actor=None,
            payload={
                "address": self.address(),
                "shipping_selections": {},
                "coupon_code": coupon_code,
                "age_confirmed": True,
                "accept_changes": False,
                "gift": gift or {},
            },
            idempotency_key=str(uuid.uuid4()),
        )
        return checkout, token

    def captured_order(self) -> tuple[Order, str, str]:
        checkout, guest_token = self.quote(coupon_code="SYNWELCOME10")
        from commerce.services import confirm_checkout

        confirm_checkout(
            checkout=checkout,
            actor=None,
            accepted_documents=checkout_documents(),
        )
        intent, attempt_token = create_payment_intent(
            checkout=checkout,
            actor=None,
            provider="sandbox",
            idempotency_key=str(uuid.uuid4()),
        )
        intent = simulate_sandbox_payment(attempt_token=attempt_token, outcome="captured")
        assert intent.order is not None
        return intent.order, guest_token, attempt_token

    def test_guest_cart_merge_preserves_exact_offer_and_variant(self) -> None:
        guest, token = self.cart_with_offers([self.offers[0]])
        user = User.objects.create_user(email="phase5-cart@example.invalid", password="safe-pass")
        user_cart, _ = create_or_get_cart(user=user)
        add_cart_line(cart=user_cart, offer_id=self.offers[0].id, quantity=2)

        merged = merge_guest_cart(user=user, guest_token=token)

        self.assertEqual(merged.lines.count(), 1)
        line = merged.lines.get()
        self.assertEqual(line.offer_id, self.offers[0].id)
        self.assertEqual(line.offer.sku_id, self.offers[0].sku_id)
        self.assertEqual(line.quantity, 3)
        guest.refresh_from_db()
        self.assertEqual(guest.status, guest.Status.CONVERTED)

    def test_demo_reseed_refreshes_all_purchaseability_and_identity_gates(self) -> None:
        stale = timezone.now() - timedelta(days=2)
        Offer.objects.update(source_timestamp=stale, freshness_expires_at=stale)
        OfferPrice.objects.update(observed_at=stale)
        StockItem.objects.update(source_timestamp=stale, freshness_expires_at=stale)
        self.assertTrue(
            all(not offer_public_payload(offer)["purchaseable"] for offer in self.offers)
        )

        second_owner = self.offers[1].seller.owner
        Identity.objects.filter(user=second_owner, kind=Identity.Kind.EMAIL).delete()
        call_command("seed_phase_four", with_demo=True, verbosity=0)
        call_command("seed_phase_five", with_demo=True, verbosity=0)

        refreshed = list(
            Offer.objects.filter(status=Offer.Status.ACTIVE)
            .select_related("seller", "sku", "warehouse")
            .order_by("seller__slug")
        )
        self.assertEqual(len(refreshed), 2)
        self.assertTrue(all(offer_public_payload(offer)["purchaseable"] for offer in refreshed))
        self.assertTrue(
            Identity.objects.filter(user=second_owner, kind=Identity.Kind.EMAIL).exists()
        )

    def test_quote_reserves_atomically_and_component_tree_reproduces_total(self) -> None:
        checkout, _ = self.quote(coupon_code="SYNWELCOME10")

        self.assertEqual(checkout.lines.values("seller_id").distinct().count(), 2)
        self.assertEqual(checkout.inventory_reservations.count(), 2)
        self.assertTrue(
            all(
                item.status == InventoryReservation.Status.ACTIVE
                for item in checkout.inventory_reservations.all()
            )
        )
        component_total = sum(checkout.components.values_list("amount_minor", flat=True))
        line_total = sum(checkout.lines.values_list("total_minor", flat=True))
        self.assertEqual(component_total, checkout.total_minor)
        self.assertEqual(line_total + checkout.gift_wrap_minor, checkout.total_minor)
        self.assertGreater(checkout.item_discount_minor + checkout.order_discount_minor, 0)
        self.assertGreaterEqual(checkout.shipping_discount_minor, 0)

    def test_price_change_requires_explicit_acceptance(self) -> None:
        cart, _ = self.cart_with_offers([self.offers[0]])
        price = self.offers[0].prices.get(status=OfferPrice.Status.ACTIVE)
        price.sale_minor += 100_000
        price.save(update_fields=("sale_minor", "updated_at"))

        with self.assertRaises(CommerceError) as raised:
            create_checkout(
                cart=cart,
                actor=None,
                payload={
                    "address": self.address(),
                    "shipping_selections": {},
                    "age_confirmed": True,
                    "accept_changes": False,
                },
                idempotency_key=str(uuid.uuid4()),
            )
        self.assertEqual(raised.exception.code, "checkout_changes_require_acceptance")
        self.assertEqual(raised.exception.details[0]["type"], "price_changed")

    def test_idempotency_replays_same_quote_and_rejects_changed_payload(self) -> None:
        cart, _ = self.cart_with_offers([self.offers[0]])
        key = str(uuid.uuid4())
        payload = {
            "address": self.address(),
            "shipping_selections": {},
            "age_confirmed": True,
            "accept_changes": False,
        }
        first = create_checkout(cart=cart, actor=None, payload=payload, idempotency_key=key)
        replay = create_checkout(cart=cart, actor=None, payload=payload, idempotency_key=key)
        self.assertEqual(first.id, replay.id)
        changed = {**payload, "coupon_code": "SYNWELCOME10"}
        with self.assertRaises(CommerceError) as raised:
            create_checkout(cart=cart, actor=None, payload=changed, idempotency_key=key)
        self.assertEqual(raised.exception.code, "idempotency_conflict")

    def test_expired_quote_releases_inventory_preorder_and_promotion_budget(self) -> None:
        promotion = Promotion.objects.get(code="syn-free-shipping")
        budget_before = promotion.consumed_budget_minor
        stock_before = {
            item.id: item.reserved
            for item in StockItem.objects.filter(warehouse__offers__in=self.offers)
        }
        checkout, _ = self.quote()
        promotion.refresh_from_db()
        self.assertGreater(promotion.consumed_budget_minor, budget_before)
        CheckoutSession.objects.filter(pk=checkout.pk).update(
            expires_at=timezone.now() - timedelta(seconds=1)
        )

        self.assertEqual(expire_reservations(), 1)

        checkout.refresh_from_db()
        promotion.refresh_from_db()
        self.assertEqual(checkout.status, CheckoutSession.Status.EXPIRED)
        self.assertEqual(promotion.consumed_budget_minor, budget_before)
        for stock_id, reserved in stock_before.items():
            self.assertEqual(StockItem.objects.get(pk=stock_id).reserved, reserved)

    def test_last_unit_cannot_be_reserved_twice(self) -> None:
        SampleRule.objects.update(active=False)
        offer = self.offers[0]
        stock = StockItem.objects.get(warehouse=offer.warehouse, sku=offer.sku)
        stock.on_hand = 1
        stock.reserved = 0
        stock.damaged = 0
        stock.safety_stock = 0
        stock.save()
        first_cart, _ = self.cart_with_offers([offer])
        second_cart, _ = self.cart_with_offers([offer])
        payload = {
            "address": self.address(),
            "shipping_selections": {},
            "age_confirmed": True,
            "accept_changes": False,
        }
        create_checkout(
            cart=first_cart,
            actor=None,
            payload=payload,
            idempotency_key=str(uuid.uuid4()),
        )
        with self.assertRaises(CommerceError) as raised:
            create_checkout(
                cart=second_cart,
                actor=None,
                payload=payload,
                idempotency_key=str(uuid.uuid4()),
            )
        self.assertIn(raised.exception.code, {"offer_changed", "insufficient_inventory"})
        stock.refresh_from_db()
        self.assertEqual(stock.reserved, 1)

    def test_capture_forms_one_parent_two_seller_orders_invoice_and_timeline(self) -> None:
        order, _, attempt_token = self.captured_order()
        counts = (Order.objects.count(), order.seller_orders.count())

        repeated = simulate_sandbox_payment(attempt_token=attempt_token, outcome="captured")

        self.assertEqual(repeated.order_id, order.id)
        self.assertEqual((Order.objects.count(), order.seller_orders.count()), counts)
        self.assertEqual(order.seller_orders.count(), 2)
        seller_total = sum(item.total_minor for item in order.seller_orders.all())
        self.assertEqual(seller_total, order.total_minor)
        self.assertTrue(order.invoice.number.startswith("INV-"))
        self.assertEqual(order.transitions.count(), 1)
        self.assertEqual(WebhookInbox.objects.count(), 1)
        self.assertTrue(order.public_number.startswith("ARY-"))
        self.assertNotEqual(order.public_number, str(order.id))

    def test_seller_projection_is_scoped_and_contains_no_customer_address(self) -> None:
        order, _, _ = self.captured_order()
        seller = self.offers[1].seller

        payload = order_payload(order, seller=seller)

        self.assertEqual(len(payload["seller_orders"]), 1)
        self.assertEqual(payload["seller_orders"][0]["seller"]["id"], str(seller.id))
        self.assertNotIn("address", payload)
        self.assertNotIn("phone", str(payload))

    def test_gift_data_is_encrypted_and_price_free_receipt_is_issued(self) -> None:
        wrap = GiftWrapOption.objects.get(code="syn-minimal-wrap")
        checkout, _ = self.quote(
            offers=[self.offers[0]],
            gift={
                "wrap_option_id": str(wrap.id),
                "recipient": "گیرنده خصوصی",
                "message": "پیام خصوصی هدیه",
                "hide_price": True,
            },
        )
        self.assertNotIn("نشانی ساختگی آزمون", checkout.address_encrypted)
        self.assertNotIn("پیام خصوصی هدیه", checkout.gift_instruction.message_encrypted)
        from commerce.services import confirm_checkout

        confirm_checkout(checkout=checkout, actor=None, accepted_documents=checkout_documents())
        _, token = create_payment_intent(
            checkout=checkout,
            actor=None,
            provider="sandbox",
            idempotency_key=str(uuid.uuid4()),
        )
        payment = simulate_sandbox_payment(attempt_token=token, outcome="captured")
        assert payment.order is not None
        payload = order_payload(payment.order)
        self.assertTrue(payment.order.gift_receipt.hides_prices)
        self.assertIsNotNone(payload["gift_receipt"])
        self.assertNotIn("message", payload["gift_receipt"])
        seller_total = sum(item.total_minor for item in payment.order.seller_orders.all())
        self.assertEqual(seller_total + checkout.gift_wrap_minor, payment.order.total_minor)

    def test_invalid_signature_and_amount_mismatch_are_persisted_and_do_not_order(self) -> None:
        checkout, _ = self.quote(offers=[self.offers[0]])
        from commerce.services import confirm_checkout

        confirm_checkout(checkout=checkout, actor=None, accepted_documents=checkout_documents())
        intent, _ = create_payment_intent(
            checkout=checkout,
            actor=None,
            provider="sandbox",
            idempotency_key=str(uuid.uuid4()),
        )
        attempt = intent.attempts.get()
        invalid_payload = {
            "event_id": "invalid-signature",
            "provider_reference": attempt.provider_reference,
            "status": "captured",
            "amount_minor": intent.amount_minor,
            "currency": intent.currency,
        }
        inbox, _, _ = process_payment_webhook(
            provider="sandbox", payload=invalid_payload, signature="invalid"
        )
        self.assertEqual(inbox.status, WebhookInbox.Status.REJECTED)
        mismatch_payload = {
            **invalid_payload,
            "event_id": "amount-mismatch",
            "amount_minor": intent.amount_minor + 1,
        }
        mismatch, _, _ = process_payment_webhook(
            provider="sandbox",
            payload=mismatch_payload,
            signature=sandbox_signature(mismatch_payload),
        )
        self.assertEqual(mismatch.status, WebhookInbox.Status.REJECTED)
        self.assertEqual(mismatch.error_code, "amount_or_currency_mismatch")
        self.assertFalse(Order.objects.filter(checkout=checkout).exists())

    def test_sandbox_reconciliation_matches_captured_payment(self) -> None:
        self.captured_order()

        run = reconcile_sandbox(statement_date=timezone.localdate())

        self.assertEqual(run.status, ReconciliationRun.Status.MATCHED)
        self.assertEqual(run.matched_count, 1)
        self.assertEqual(run.variance_count, 0)

    def test_guest_api_checkout_payment_and_order_access(self) -> None:
        client = APIClient()
        cart_response = client.post("/api/v1/commerce/cart/", {"currency": "IRR"}, format="json")
        self.assertEqual(cart_response.status_code, 201)
        token = cart_response.data["guest_token"]
        headers = {"HTTP_X_CART_TOKEN": token}
        for offer in self.offers:
            response = client.post(
                "/api/v1/commerce/cart/lines/",
                {"offer_id": str(offer.id), "quantity": 1},
                format="json",
                **headers,
            )
            self.assertEqual(response.status_code, 201)
        checkout_response = client.post(
            "/api/v1/commerce/checkouts/",
            {
                "address": self.address(),
                "shipping_selections": {},
                "coupon_code": "SYNWELCOME10",
                "age_confirmed": True,
            },
            format="json",
            HTTP_IDEMPOTENCY_KEY=str(uuid.uuid4()),
            **headers,
        )
        self.assertEqual(checkout_response.status_code, 201, checkout_response.data)
        checkout_id = checkout_response.data["id"]
        documents = client.get("/api/v1/commerce/checkout-documents/").data["documents"]
        confirmed = client.post(
            f"/api/v1/commerce/checkouts/{checkout_id}/confirm/",
            {"accepted_documents": documents},
            format="json",
            **headers,
        )
        self.assertEqual(confirmed.status_code, 200, confirmed.data)
        payment = client.post(
            f"/api/v1/commerce/checkouts/{checkout_id}/payments/",
            {"provider": "sandbox"},
            format="json",
            HTTP_IDEMPOTENCY_KEY=str(uuid.uuid4()),
            **headers,
        )
        self.assertEqual(payment.status_code, 201, payment.data)
        attempt_token = payment.data["attempt"]["redirect_url"].split("token=", 1)[1]
        captured = client.post(
            "/api/v1/commerce/payments/sandbox/complete/",
            {"attempt_token": attempt_token, "outcome": "captured"},
            format="json",
        )
        self.assertEqual(captured.status_code, 200, captured.data)
        public_number = captured.data["order_public_number"]
        detail = client.get(f"/api/v1/commerce/orders/{public_number}/", **headers)
        self.assertEqual(detail.status_code, 200, detail.data)
        self.assertEqual(len(detail.data["seller_orders"]), 2)
        self.assertNotIn("address", detail.data)
        self.assertEqual(PaymentIntent.objects.get(pk=payment.data["id"]).status, "captured")
