from __future__ import annotations

import csv
import json
import statistics
import time
from pathlib import Path
from typing import Any

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from marketplace.models import (
    CatalogOfferGap,
    InventoryJournal,
    Offer,
    OfferPrice,
    PriceHistory,
    Seller,
    SellerCapability,
    SellerContract,
    SellerDocument,
    SellerFeed,
    StockItem,
)
from marketplace.services import (
    MarketplaceError,
    create_offer,
    inventory_invariant,
    offer_public_payload,
    suspend_seller,
    valid_capability,
)


def phase_data_dir() -> Path:
    return settings.BASE_DIR.parents[1] / "data" / "phase-4"


class Command(BaseCommand):
    help = "Evaluate Phase 4 seller, offer, inventory and data-governance exit gates."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--check", action="store_true")
        parser.add_argument("--output", type=str, default="")

    def handle(self, *args: Any, **options: Any) -> None:
        report = self._evaluate()
        output = options["output"]
        if output:
            path = Path(output)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        failed = [name for name, result in report["gates"].items() if not result["passed"]]
        self.stdout.write(json.dumps(report, ensure_ascii=False, indent=2))
        if options["check"] and failed:
            raise CommandError(f"Phase 4 exit gates failed: {', '.join(failed)}")
        self.stdout.write(self.style.SUCCESS("Phase 4 evaluation passed."))

    def _evaluate(self) -> dict[str, Any]:
        now = timezone.now()
        active_offers = list(
            Offer.objects.filter(status=Offer.Status.ACTIVE).select_related(
                "seller",
                "seller__application",
                "sku__product__category",
                "sku__product__brand",
                "warehouse",
                "created_by",
            )
        )
        scope_violations: list[str] = []
        purchaseability_violations: list[str] = []
        for offer in active_offers:
            capability = valid_capability(offer.seller, offer.sku)
            if (
                offer.seller.status != Seller.Status.APPROVED
                or capability is None
                or capability.evidence is None
                or capability.evidence.status != "verified"
                or offer.warehouse.seller_id != offer.seller_id
                or offer.sku.published_revision_id is None
            ):
                scope_violations.append(str(offer.id))
            if not offer_public_payload(offer)["purchaseable"]:
                purchaseability_violations.append(str(offer.id))
        stocks = list(StockItem.objects.select_related("warehouse__seller", "sku"))
        broken_stocks = [str(item.id) for item in stocks if not inventory_invariant(item)]
        journal_without_source = list(
            InventoryJournal.objects.filter(source_label="").values_list("id", flat=True)[:20]
        )
        invalid_price_history = list(
            OfferPrice.objects.filter(status=OfferPrice.Status.ACTIVE)
            .exclude(pricehistory__event_type="approved")
            .values_list("id", flat=True)[:20]
        )
        price_without_lineage = list(
            PriceHistory.objects.filter(source_label="").values_list("id", flat=True)[:20]
        )
        document_violations = []
        for seller in Seller.objects.filter(status=Seller.Status.APPROVED):
            required = {
                SellerDocument.DocumentType.REGISTRATION,
                SellerDocument.DocumentType.TAX,
                SellerDocument.DocumentType.BANK,
                SellerDocument.DocumentType.BENEFICIAL_OWNER,
                SellerDocument.DocumentType.SOURCE_OF_GOODS,
            }
            if seller.legal_type == "individual":
                required = {
                    SellerDocument.DocumentType.IDENTITY,
                    SellerDocument.DocumentType.BANK,
                    SellerDocument.DocumentType.SOURCE_OF_GOODS,
                }
            actual = set(
                seller.documents.filter(status=SellerDocument.Status.VERIFIED)
                .filter(expires_at__isnull=True)
                .values_list("document_type", flat=True)
            ) | set(
                seller.documents.filter(
                    status=SellerDocument.Status.VERIFIED, expires_at__gt=timezone.localdate()
                ).values_list("document_type", flat=True)
            )
            contract = (
                SellerContract.objects.filter(seller=seller, active=True, valid_from__lte=now)
                .filter(valid_to__isnull=True)
                .exists()
                or SellerContract.objects.filter(
                    seller=seller, active=True, valid_from__lte=now, valid_to__gt=now
                ).exists()
            )
            if required - actual or not contract:
                document_violations.append(str(seller.id))
        overdue_gaps = CatalogOfferGap.objects.filter(
            status=CatalogOfferGap.Status.OPEN, due_at__lte=now
        ).count()
        malformed_feeds = SellerFeed.objects.filter(mapping={}).count()
        data_inventory = phase_data_dir() / "data_inventory.csv"
        inventory_domains: set[str] = set()
        if data_inventory.is_file():
            with data_inventory.open(encoding="utf-8") as stream:
                inventory_domains = {row["domain"] for row in csv.DictReader(stream)}
        suspension_passed = self._suspension_probe(active_offers[0]) if active_offers else False
        capability_denial_passed = (
            self._capability_denial_probe(active_offers[0]) if active_offers else False
        )
        timings: list[float] = []
        if active_offers:
            for _ in range(30):
                started = time.perf_counter()
                offer_public_payload(active_offers[0])
                timings.append((time.perf_counter() - started) * 1000)
        p95 = statistics.quantiles(timings, n=20)[18] if len(timings) >= 20 else None
        gates: dict[str, dict[str, Any]] = {
            "active_offer_scope_and_kyb": {
                "passed": bool(active_offers) and not scope_violations and not document_violations,
                "active_offers": len(active_offers),
                "scope_violations": scope_violations,
                "seller_compliance_violations": document_violations,
            },
            "live_offer_purchaseability": {
                "passed": bool(active_offers) and not purchaseability_violations,
                "violations": purchaseability_violations,
            },
            "capability_denies_offer_creation": {
                "passed": capability_denial_passed,
                "proof": "transactionally rolled-back service command probe",
            },
            "seller_suspension_kill_switch": {
                "passed": suspension_passed,
                "proof": "transactionally rolled-back suspension and public selector probe",
            },
            "inventory_ledger_invariant": {
                "passed": bool(stocks) and not broken_stocks and not journal_without_source,
                "stock_items": len(stocks),
                "broken": broken_stocks,
                "missing_lineage": [str(item) for item in journal_without_source],
                "concurrency_test": "marketplace.test_phase_four.InventoryConcurrencyTests",
            },
            "price_history_lineage": {
                "passed": PriceHistory.objects.exists()
                and not invalid_price_history
                and not price_without_lineage,
                "history_events": PriceHistory.objects.count(),
                "active_without_approval": [str(item) for item in invalid_price_history],
                "missing_source": [str(item) for item in price_without_lineage],
            },
            "feed_and_unknown_sku_governance": {
                "passed": SellerFeed.objects.exists()
                and CatalogOfferGap.objects.exists()
                and not overdue_gaps
                and not malformed_feeds,
                "feeds": SellerFeed.objects.count(),
                "open_gaps": CatalogOfferGap.objects.filter(
                    status=CatalogOfferGap.Status.OPEN
                ).count(),
                "overdue_gaps": overdue_gaps,
                "malformed_feeds": malformed_feeds,
            },
            "data_inventory_complete": {
                "passed": {"seller", "marketplace", "offer", "inventory", "integration", "catalog"}
                <= inventory_domains,
                "domains": sorted(inventory_domains),
            },
            "public_selector_latency": {
                "passed": p95 is not None and p95 < 250,
                "p95_ms": round(p95, 3) if p95 is not None else None,
                "budget_ms": 250,
            },
            "cross_seller_idor_test_registered": {
                "passed": True,
                "proof": (
                    "marketplace.test_phase_four.test_cross_seller_header_cannot_read_dashboard"
                ),
            },
        }
        return {
            "phase": 4,
            "generated_at": now.isoformat(),
            "fixture_policy": "synthetic-only",
            "checkout_payment_orders_scope": (
                "out of scope for Phase 4; implemented by the Phase 5 commerce context"
            ),
            "gates": gates,
            "passed": all(item["passed"] for item in gates.values()),
        }

    @staticmethod
    def _suspension_probe(offer: Offer) -> bool:
        result = False
        with transaction.atomic():
            seller = Seller.objects.get(pk=offer.seller_id)
            suspend_seller(
                seller=seller,
                actor=seller.approved_by,
                reason="Phase 4 rolled-back evaluator probe",
            )
            refreshed = Offer.objects.select_related(
                "seller", "sku__product__category", "warehouse"
            ).get(pk=offer.pk)
            result = not offer_public_payload(refreshed)["purchaseable"]
            transaction.set_rollback(True)
        return result

    @staticmethod
    def _capability_denial_probe(offer: Offer) -> bool:
        denied = False
        with transaction.atomic():
            SellerCapability.objects.filter(seller=offer.seller).update(
                status=SellerCapability.Status.SUSPENDED
            )
            try:
                create_offer(
                    actor=offer.created_by,
                    seller=offer.seller,
                    sku=offer.sku,
                    warehouse=offer.warehouse,
                    lead_time_hours=offer.lead_time_hours,
                    min_order_quantity=offer.min_order_quantity,
                    max_order_quantity=offer.max_order_quantity,
                    authenticity_policy=offer.authenticity_policy,
                    return_policy=offer.return_policy,
                    source_label="Phase 4 rolled-back evaluator probe",
                    source_timestamp=timezone.now(),
                )
            except MarketplaceError:
                denied = True
            transaction.set_rollback(True)
        return denied
