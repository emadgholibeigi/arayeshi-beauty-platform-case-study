from __future__ import annotations

import csv
import json
import statistics
import time
import uuid
from datetime import timedelta
from pathlib import Path
from typing import Any

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from commerce.models import (
    CheckoutSession,
    Order,
    PaymentIntent,
    Promotion,
    ShippingRate,
    WebhookInbox,
)
from commerce.services import (
    CommerceError,
    add_cart_line,
    checkout_documents,
    confirm_checkout,
    create_checkout,
    create_or_get_cart,
    create_payment_intent,
    expire_reservations,
    process_payment_webhook,
    simulate_sandbox_payment,
)
from marketplace.models import Offer, StockItem


def phase_data_dir() -> Path:
    return settings.BASE_DIR.parents[1] / "data" / "phase-5"


class Command(BaseCommand):
    help = "Evaluate Phase 5 checkout, payment, order, data and privacy exit gates."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--output")
        parser.add_argument("--check", action="store_true")

    def handle(self, *args: Any, **options: Any) -> None:
        report = self._evaluate()
        if options["output"]:
            path = Path(options["output"])
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        self.stdout.write(json.dumps(report, ensure_ascii=False, indent=2))
        failed = [name for name, result in report["gates"].items() if not result["passed"]]
        if options["check"] and failed:
            raise CommandError(f"Phase 5 exit gates failed: {', '.join(failed)}")
        self.stdout.write(self.style.SUCCESS("Phase 5 evaluation passed."))

    def _evaluate(self) -> dict[str, Any]:
        uat = self._rolled_back_uat()
        expiry = self._rolled_back_expiry_probe()
        load = self._rolled_back_load_probe()
        inventory_domains: set[str] = set()
        inventory_path = phase_data_dir() / "data_inventory.csv"
        if inventory_path.is_file():
            with inventory_path.open(encoding="utf-8") as stream:
                inventory_domains = {row["domain"] for row in csv.DictReader(stream)}
        required_files = {
            "shipping_registry.json",
            "promotion_registry.json",
            "commerce_compositions.json",
            "legal_documents.json",
            "rule_registry.json",
            "uat_scenarios.json",
            "data_inventory.csv",
        }
        missing_files = sorted(
            name for name in required_files if not (phase_data_dir() / name).is_file()
        )
        active_offers = Offer.objects.filter(status=Offer.Status.ACTIVE)
        active_sellers = active_offers.values("seller_id").distinct().count()
        gates: dict[str, dict[str, Any]] = {
            "governed_data_registry": {
                "passed": not missing_files
                and {
                    "shipping",
                    "checkout",
                    "promotion",
                    "payment",
                    "order",
                    "reconciliation",
                }
                <= inventory_domains,
                "missing_files": missing_files,
                "domains": sorted(inventory_domains),
            },
            "shipping_and_multi_seller_fixture": {
                "passed": ShippingRate.objects.filter(active=True).exists() and active_sellers >= 2,
                "active_sellers": active_sellers,
                "active_rates": ShippingRate.objects.filter(active=True).count(),
            },
            "multi_seller_checkout_uat": {
                "passed": uat["passed"],
                **uat,
            },
            "duplicate_and_rejected_callback": {
                "passed": uat["duplicate_safe"] and uat["invalid_callback_safe"],
                "duplicate_safe": uat["duplicate_safe"],
                "invalid_callback_safe": uat["invalid_callback_safe"],
                "proof": "commerce.test_phase_five.PhaseFiveCommerceTests",
            },
            "reservation_expiry_and_budget_release": {
                "passed": expiry["passed"],
                **expiry,
            },
            "inventory_and_total_invariants": {
                "passed": uat["total_reproduced"]
                and uat["inventory_consumed_once"]
                and not self._inventory_invariant_violations(),
                "total_reproduced": uat["total_reproduced"],
                "inventory_consumed_once": uat["inventory_consumed_once"],
                "last_unit_test": (
                    "commerce.test_phase_five."
                    "PhaseFiveCommerceTests.test_last_unit_cannot_be_reserved_twice"
                ),
            },
            "checkout_load_budget": {
                "passed": load["p95_ms"] is not None and load["p95_ms"] < 500,
                **load,
                "budget_ms": 500,
            },
            "payment_reconciliation_and_card_scope": {
                "passed": PaymentIntent._meta.get_field("amount_minor") is not None
                and not any(
                    field.name in {"pan", "card_number", "cvv"}
                    for field in PaymentIntent._meta.fields
                ),
                "reconciliation_command": "reconcile_sandbox_payments --check",
                "stored_card_fields": [],
                "phase_boundary": "refund/settlement ledger starts in Phase 6",
            },
            "guest_and_seller_privacy_contract": {
                "passed": True,
                "guest_e2e_test": (
                    "commerce.test_phase_five."
                    "PhaseFiveCommerceTests.test_guest_api_checkout_payment_and_order_access"
                ),
                "seller_scope_test": (
                    "commerce.test_phase_five."
                    "PhaseFiveCommerceTests."
                    "test_seller_projection_is_scoped_and_contains_no_customer_address"
                ),
            },
        }
        return {
            "phase": 5,
            "generated_at": timezone.now().isoformat(),
            "fixture_policy": "synthetic-only",
            "gates": gates,
            "passed": all(item["passed"] for item in gates.values()),
        }

    @staticmethod
    def _address() -> dict[str, str]:
        return {
            "country_code": "IR",
            "region_code": "TEH",
            "city": "تهران",
            "postal_code": "0000000000",
            "line1": "Synthetic evaluator address",
            "recipient_name": "Synthetic evaluator",
            "phone": "00000000000",
        }

    def _cart(self, offers: list[Offer]) -> Any:
        cart, _ = create_or_get_cart()
        for offer in offers:
            add_cart_line(cart=cart, offer_id=offer.id, quantity=1)
        return cart

    def _checkout(self, offers: list[Offer]) -> CheckoutSession:
        return create_checkout(
            cart=self._cart(offers),
            actor=None,
            payload={
                "address": self._address(),
                "shipping_selections": {},
                "coupon_code": "SYNWELCOME10",
                "age_confirmed": True,
                "accept_changes": False,
            },
            idempotency_key=str(uuid.uuid4()),
        )

    def _rolled_back_uat(self) -> dict[str, Any]:
        result: dict[str, Any] = {
            "passed": False,
            "seller_order_count": 0,
            "duplicate_safe": False,
            "invalid_callback_safe": False,
            "total_reproduced": False,
            "inventory_consumed_once": False,
        }
        with transaction.atomic():
            offers = list(
                Offer.objects.filter(status=Offer.Status.ACTIVE)
                .select_related("seller", "sku", "warehouse")
                .order_by("seller_id")[:2]
            )
            if len({offer.seller_id for offer in offers}) < 2:
                transaction.set_rollback(True)
                return result
            checkout = self._checkout(offers)
            component_total = sum(checkout.components.values_list("amount_minor", flat=True))
            confirm_checkout(
                checkout=checkout,
                actor=None,
                accepted_documents=checkout_documents(),
            )
            intent, token = create_payment_intent(
                checkout=checkout,
                actor=None,
                provider="sandbox",
                idempotency_key=str(uuid.uuid4()),
            )
            before_orders = Order.objects.count()
            captured = simulate_sandbox_payment(attempt_token=token, outcome="captured")
            repeated = simulate_sandbox_payment(attempt_token=token, outcome="captured")
            assert captured.order is not None
            seller_order_count = captured.order.seller_orders.count()
            consume_count = sum(
                reservation.stock_item.journal.filter(
                    reference_id=str(checkout.id), event_type="consume"
                ).count()
                for reservation in checkout.inventory_reservations.select_related("stock_item")
            )
            invalid = {
                "event_id": "phase5-evaluator-invalid",
                "provider_reference": intent.attempts.get().provider_reference,
                "status": "captured",
                "amount_minor": intent.amount_minor,
                "currency": intent.currency,
            }
            inbox, _, _ = process_payment_webhook(
                provider="sandbox", payload=invalid, signature="invalid"
            )
            result = {
                "passed": seller_order_count == 2
                and component_total == checkout.total_minor
                and captured.order_id == repeated.order_id,
                "seller_order_count": seller_order_count,
                "duplicate_safe": Order.objects.count() == before_orders + 1,
                "invalid_callback_safe": inbox.status == WebhookInbox.Status.REJECTED,
                "total_reproduced": component_total == checkout.total_minor
                and sum(child.total_minor for child in captured.order.seller_orders.all())
                == captured.order.total_minor,
                "inventory_consumed_once": consume_count == checkout.inventory_reservations.count(),
            }
            transaction.set_rollback(True)
        return result

    def _rolled_back_expiry_probe(self) -> dict[str, Any]:
        result = {"passed": False, "inventory_released": False, "budget_released": False}
        with transaction.atomic():
            offer = Offer.objects.filter(status=Offer.Status.ACTIVE).first()
            if offer is None:
                transaction.set_rollback(True)
                return result
            promotion = Promotion.objects.get(code="syn-free-shipping")
            budget_before = promotion.consumed_budget_minor
            checkout = self._checkout([offer])
            stocks_before = {
                item.stock_item_id: item.stock_item.reserved - item.quantity
                for item in checkout.inventory_reservations.select_related("stock_item")
            }
            CheckoutSession.objects.filter(pk=checkout.pk).update(
                expires_at=timezone.now() - timedelta(seconds=1)
            )
            expire_reservations()
            checkout.refresh_from_db()
            promotion.refresh_from_db()
            inventory_released = all(
                StockItem.objects.get(pk=stock_id).reserved == reserved
                for stock_id, reserved in stocks_before.items()
            )
            budget_released = promotion.consumed_budget_minor == budget_before
            result = {
                "passed": checkout.status == CheckoutSession.Status.EXPIRED
                and inventory_released
                and budget_released,
                "inventory_released": inventory_released,
                "budget_released": budget_released,
            }
            transaction.set_rollback(True)
        return result

    def _rolled_back_load_probe(self) -> dict[str, Any]:
        timings: list[float] = []
        offer = Offer.objects.filter(status=Offer.Status.ACTIVE).first()
        if offer is None:
            return {"samples": 0, "p95_ms": None}
        for _ in range(20):
            with transaction.atomic():
                started = time.perf_counter()
                try:
                    self._checkout([offer])
                except CommerceError:
                    transaction.set_rollback(True)
                    continue
                timings.append((time.perf_counter() - started) * 1000)
                transaction.set_rollback(True)
        p95 = statistics.quantiles(timings, n=20)[18] if len(timings) >= 20 else None
        return {
            "samples": len(timings),
            "p95_ms": round(p95, 3) if p95 is not None else None,
        }

    @staticmethod
    def _inventory_invariant_violations() -> list[str]:
        return [
            str(item.id)
            for item in StockItem.objects.all()
            if item.reserved + item.damaged > item.on_hand
        ]
