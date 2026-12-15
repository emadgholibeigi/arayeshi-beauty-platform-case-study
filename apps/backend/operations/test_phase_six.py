from __future__ import annotations

import uuid
from datetime import timedelta

from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone

from commerce.models import PaymentIntent
from commerce.services import (
    add_cart_line,
    checkout_documents,
    confirm_checkout,
    create_checkout,
    create_or_get_cart,
    create_payment_intent,
    simulate_sandbox_payment,
)
from iam.models import User
from marketplace.models import Offer, StockItem
from operations.models import Carrier, Refund, Shipment, WalletEntry
from operations.services import (
    OperationsError,
    apply_carrier_event,
    apply_wallet_entry,
    approve_refund,
    approve_settlement,
    complete_refund,
    create_fulfillment_package,
    create_return_case,
    create_settlement,
    create_shipment,
    create_statement,
    inspect_return,
    journal_invariants,
    open_return_dispute,
    pay_settlement,
    recognize_order_financials,
    register_payment_dispute,
    request_refund,
    resolve_return_dispute,
)


class PhaseSixOperationsTests(TestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        for phase in ("one", "two", "three", "four", "five"):
            options = {"verbosity": 0}
            if phase != "one":
                options["with_demo"] = True
            call_command(f"seed_phase_{phase}", **options)
        call_command("seed_phase_six", verbosity=0)
        cls.buyer = User.objects.create_user(
            email="phase6-buyer@example.invalid", password="safe-pass"
        )
        cls.staff_a = User.objects.create_user(
            email="phase6-finance-a@example.invalid",
            password="safe-pass",
            is_staff=True,
        )
        cls.staff_b = User.objects.create_user(
            email="phase6-finance-b@example.invalid",
            password="safe-pass",
            is_staff=True,
        )

    @staticmethod
    def address() -> dict[str, str]:
        return {
            "country_code": "IR",
            "region_code": "TEH",
            "city": "تهران",
            "postal_code": "0000000000",
            "line1": "Synthetic phase six address",
            "recipient_name": "Synthetic buyer",
            "phone": "00000000000",
        }

    def captured_order(self):
        offer = Offer.objects.filter(status=Offer.Status.ACTIVE).order_by("seller_id").first()
        assert offer is not None
        cart, _ = create_or_get_cart(user=self.buyer)
        add_cart_line(cart=cart, offer_id=offer.id, quantity=1)
        checkout = create_checkout(
            cart=cart,
            actor=self.buyer,
            payload={
                "address": self.address(),
                "shipping_selections": {},
                "age_confirmed": True,
                "accept_changes": False,
            },
            idempotency_key=str(uuid.uuid4()),
        )
        confirm_checkout(
            checkout=checkout,
            actor=self.buyer,
            accepted_documents=checkout_documents(),
        )
        _, token = create_payment_intent(
            checkout=checkout,
            actor=self.buyer,
            provider="sandbox",
            idempotency_key=str(uuid.uuid4()),
        )
        intent = simulate_sandbox_payment(attempt_token=token, outcome="captured")
        assert intent.order is not None
        return intent.order

    def delivered_order(self):
        order = self.captured_order()
        seller_order = order.seller_orders.get()
        order_line = seller_order.lines.get(is_sample=False)
        package = create_fulfillment_package(
            seller_order=seller_order,
            actor=seller_order.seller.owner,
            lines=[{"order_line_id": order_line.id, "quantity": 1, "lot_code": "SYN-P6"}],
            weight_grams=250,
        )
        shipment = create_shipment(
            package=package,
            carrier=Carrier.objects.get(code="sandbox-carrier"),
            tracking_code=f"TRACK-{uuid.uuid4()}",
            actor=seller_order.seller.owner,
        )
        delivered_at = timezone.now()
        apply_carrier_event(
            shipment=shipment,
            external_event_id=str(uuid.uuid4()),
            status=Shipment.Status.DELIVERED,
            occurred_at=delivered_at,
            payload={"status": "delivered", "proof": {"recipient": "REDACTED"}},
        )
        shipment.refresh_from_db()
        return order, shipment, order_line

    def test_package_quantities_and_out_of_order_carrier_events_are_safe(self) -> None:
        order, shipment, line = self.delivered_order()
        with self.assertRaises(OperationsError) as raised:
            create_fulfillment_package(
                seller_order=order.seller_orders.get(),
                actor=order.seller_orders.get().seller.owner,
                lines=[{"order_line_id": line.id, "quantity": 1}],
                weight_grams=100,
            )
        self.assertEqual(raised.exception.code, "package_quantity")
        event, duplicate = apply_carrier_event(
            shipment=shipment,
            external_event_id="late-in-transit-event",
            status=Shipment.Status.IN_TRANSIT,
            occurred_at=shipment.delivered_at - timedelta(hours=1),
            payload={"status": "in_transit"},
        )
        shipment.refresh_from_db()
        self.assertFalse(event.applied)
        self.assertFalse(duplicate)
        self.assertEqual(shipment.status, Shipment.Status.DELIVERED)

    def test_partial_return_refund_and_inventory_are_exactly_once(self) -> None:
        order, _, line = self.delivered_order()
        stock = StockItem.objects.get(
            warehouse=line.checkout_line.warehouse, sku=line.checkout_line.sku
        )
        before = stock.on_hand
        case = create_return_case(
            order=order,
            user=self.buyer,
            reason_code="damaged",
            description="Synthetic return",
            items=[{"order_line_id": line.id, "quantity": 1}],
        )
        item = case.items.get()
        inspect_return(
            return_case=case,
            actor=self.staff_a,
            outcomes=[{"return_item_id": item.id, "outcome": "restock", "evidence": []}],
            note="Synthetic inspection passed",
        )
        stock.refresh_from_db()
        self.assertEqual(stock.on_hand, before + 1)
        refund = request_refund(
            return_case=case, actor=self.staff_a, idempotency_key="phase6-refund"
        )
        replay = request_refund(
            return_case=case, actor=self.staff_a, idempotency_key="phase6-refund"
        )
        self.assertEqual(refund.id, replay.id)
        if refund.requires_second_approval:
            refund = approve_refund(refund=refund, actor=self.staff_b, reason="Four-eyes")
        refund = complete_refund(refund=refund, actor=self.staff_b)
        order.payment_intent.refresh_from_db()
        self.assertEqual(refund.status, Refund.Status.SUCCEEDED)
        self.assertIn(
            order.payment_intent.status,
            {PaymentIntent.Status.PARTIALLY_REFUNDED, PaymentIntent.Status.REFUNDED},
        )
        self.assertEqual(journal_invariants(), [])

    def test_sale_journal_statement_and_four_eyes_settlement(self) -> None:
        order = self.captured_order()
        recognize_order_financials(order=order, actor=self.staff_a)
        seller = order.seller_orders.get().seller
        statement = create_statement(
            seller=seller,
            period_start=timezone.localdate() - timedelta(days=1),
            period_end=timezone.localdate() + timedelta(days=1),
        )
        settlement = create_settlement(statement=statement, actor=self.staff_a)
        with self.assertRaises(OperationsError):
            approve_settlement(settlement=settlement, actor=self.staff_a, reason="self")
        settlement = approve_settlement(
            settlement=settlement, actor=self.staff_b, reason="Independent finance review"
        )
        settlement = pay_settlement(settlement=settlement, actor=self.staff_b)
        self.assertEqual(settlement.status, settlement.Status.PAID)
        self.assertEqual(journal_invariants(), [])

    def test_return_dispute_has_independent_resolution_and_auditable_impact(self) -> None:
        order, _, line = self.delivered_order()
        case = create_return_case(
            order=order,
            user=self.buyer,
            reason_code="damaged",
            description="Disputed synthetic return",
            items=[{"order_line_id": line.id, "quantity": 1}],
        )
        dispute = open_return_dispute(
            return_case=case,
            user=self.buyer,
            reason_code="eligibility_appeal",
            statement="I request an independent review",
            evidence=[{"type": "synthetic"}],
        )
        self.assertEqual(dispute.return_case.status, "disputed")
        dispute = resolve_return_dispute(
            dispute=dispute,
            actor=self.staff_b,
            resolution_code="customer_upheld",
            resolution_note="Independent review completed",
            impact_snapshot={
                "return_status": "eligible",
                "financial": "refund_after_inspection",
                "inventory": "inspection_required",
                "seller_score": "quality_case_recorded",
            },
        )
        dispute.return_case.refresh_from_db()
        self.assertEqual(dispute.status, "resolved")
        self.assertEqual(dispute.return_case.status, "eligible")

    def test_wallet_and_chargeback_are_immutable_idempotent_ledgers(self) -> None:
        credit = apply_wallet_entry(
            user=self.buyer,
            currency="IRR",
            amount_minor=5000,
            event_type="manual_test_credit",
            reference_type="acceptance",
            reference_id="wallet-1",
            actor=self.staff_a,
        )
        replay = apply_wallet_entry(
            user=self.buyer,
            currency="IRR",
            amount_minor=5000,
            event_type="manual_test_credit",
            reference_type="acceptance",
            reference_id="wallet-1",
            actor=self.staff_a,
        )
        self.assertEqual(credit.id, replay.id)
        debit = apply_wallet_entry(
            user=self.buyer,
            currency="IRR",
            amount_minor=-2000,
            event_type="wallet_spend",
            reference_type="acceptance",
            reference_id="wallet-2",
            actor=self.buyer,
        )
        self.assertEqual(debit.available_after_minor, 3000)
        with self.assertRaisesMessage(ValueError, "immutable"):
            entry = WalletEntry.objects.get(pk=debit.id)
            entry.amount_minor = -1
            entry.save()
        order = self.captured_order()
        dispute = register_payment_dispute(
            payment_intent=order.payment_intent,
            provider_reference="phase6-chargeback-1",
            amount_minor=order.total_minor,
            reason_code="provider_chargeback",
            evidence=[{"provider": "sandbox"}],
        )
        order.payment_intent.refresh_from_db()
        self.assertEqual(order.payment_intent.status, PaymentIntent.Status.DISPUTED)
        self.assertEqual(
            dispute.seller_impact["seller_orders"],
            [order.seller_orders.get().public_number],
        )
        self.assertEqual(journal_invariants(), [])
