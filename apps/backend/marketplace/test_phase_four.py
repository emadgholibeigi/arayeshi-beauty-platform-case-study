from __future__ import annotations

import threading
import uuid
from types import SimpleNamespace

from django.core.management import call_command
from django.db import close_old_connections, connection
from django.test import TestCase, TransactionTestCase
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from catalog.models import SKU
from discovery.search import search_products
from iam.models import Role, RoleAssignment, User
from marketplace.models import (
    CatalogOfferGap,
    InventoryJournal,
    Offer,
    OfferPrice,
    PriceHistory,
    Seller,
    SellerApplication,
    SellerCapability,
    SellerMember,
    StockItem,
)
from marketplace.services import (
    MarketplaceError,
    adjust_inventory,
    commerce_summary,
    create_offer,
    dashboard_payload,
    ingest_feed_rows,
    inventory_invariant,
    offer_public_payload,
    review_application,
    review_price,
    suspend_seller,
)


class PhaseFourMarketplaceTests(TestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        call_command("seed_phase_one", verbosity=0)
        call_command("seed_phase_two", with_demo=True, verbosity=0)
        call_command("seed_phase_four", with_demo=True, verbosity=0)

    def setUp(self) -> None:
        self.client = APIClient()
        self.seller = Seller.objects.get(slug="lumera-demo-seller")
        self.owner = self.seller.owner
        self.verifier = User.objects.get(email="phase4-verifier@example.invalid")
        self.offer = self.seller.offers.get()
        self.stock = StockItem.objects.get(warehouse=self.offer.warehouse, sku=self.offer.sku)

    def authenticate(self, user: User) -> None:
        self.client.force_authenticate(
            user=user,
            token=SimpleNamespace(mfa_verified_at=timezone.now()),
        )

    def test_public_offer_has_transparent_price_stock_seller_and_selection(self) -> None:
        response = self.client.get(
            reverse("marketplace-product-offers", kwargs={"slug": self.offer.sku.product.slug})
        )
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["selected_offer_id"], str(self.offer.id))
        self.assertTrue(payload["offers"][0]["purchaseable"])
        self.assertEqual(payload["offers"][0]["price"]["final_minor"], 4_500_000)
        self.assertEqual(payload["offers"][0]["available"], 40)
        self.assertIn("selection_explanation", payload["offers"][0])

    def test_public_seller_profile_exposes_no_kyb_or_bank_data(self) -> None:
        response = self.client.get(reverse("public-seller", kwargs={"slug": self.seller.slug}))
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["verification"], "seller_verified")
        self.assertNotIn("application", payload)
        self.assertNotIn("owner", payload)

    def test_application_api_never_returns_encrypted_or_hashed_identifiers(self) -> None:
        self.authenticate(self.owner)
        response = self.client.get(reverse("seller-applications"))
        self.assertEqual(response.status_code, 200)
        serialized = response.content.decode()
        self.assertNotIn("sensitive_payload", serialized)
        self.assertNotIn("registration_number_hash", serialized)
        self.assertNotIn("tax_id_hash", serialized)
        self.assertNotIn("SYN-REG-0001", serialized)

    def test_cross_seller_header_cannot_read_dashboard(self) -> None:
        outsider = User.objects.create_user(email="other-seller@example.invalid")
        application = SellerApplication.objects.create(
            applicant=outsider,
            legal_type=SellerApplication.LegalType.COMPANY,
            display_name="Other synthetic seller",
            registration_country="ZZ",
            status=SellerApplication.Status.APPROVED,
        )
        other_seller = Seller.objects.create(
            application=application,
            owner=outsider,
            display_name="Other synthetic seller",
            slug="other-synthetic-seller",
            legal_type=application.legal_type,
            registration_country="ZZ",
            approved_by=self.verifier,
            approved_at=timezone.now(),
        )
        SellerMember.objects.create(
            seller=other_seller,
            user=outsider,
            role=SellerMember.Role.OWNER,
            accepted_at=timezone.now(),
        )
        RoleAssignment.objects.create(
            user=outsider,
            role=Role.objects.get(code="seller_owner"),
            scope_type="seller",
            scope_id=str(other_seller.id),
            reason="Cross-seller test",
        )
        self.authenticate(outsider)
        response = self.client.get(
            reverse("seller-dashboard"), HTTP_X_SELLER_ID=str(self.seller.id)
        )
        self.assertEqual(response.status_code, 404)

    def test_seller_endpoints_require_recent_mfa(self) -> None:
        self.client.force_authenticate(
            user=self.owner,
            token=SimpleNamespace(mfa_verified_at=None),
        )
        response = self.client.get(reverse("seller-dashboard"))
        self.assertEqual(response.status_code, 403)

    def test_unapproved_seller_cannot_create_offer(self) -> None:
        self.seller.status = Seller.Status.SUSPENDED
        self.seller.save(update_fields=("status", "updated_at"))
        with self.assertRaisesRegex(MarketplaceError, "not permitted"):
            create_offer(
                actor=self.owner,
                seller=self.seller,
                sku=self.offer.sku,
                warehouse=self.offer.warehouse,
                lead_time_hours=24,
                min_order_quantity=1,
                max_order_quantity=10,
                authenticity_policy="Synthetic",
                return_policy="Synthetic",
                source_label="test",
                source_timestamp=timezone.now(),
            )

    def test_seller_without_capability_cannot_create_offer(self) -> None:
        self.seller.capabilities.update(status=SellerCapability.Status.SUSPENDED)
        with self.assertRaisesRegex(MarketplaceError, "capability_not_active"):
            create_offer(
                actor=self.owner,
                seller=self.seller,
                sku=self.offer.sku,
                warehouse=self.offer.warehouse,
                lead_time_hours=24,
                min_order_quantity=1,
                max_order_quantity=10,
                authenticity_policy="Synthetic",
                return_policy="Synthetic",
                source_label="test",
                source_timestamp=timezone.now(),
            )

    def test_inventory_replay_is_idempotent_and_payload_bound(self) -> None:
        first = adjust_inventory(
            actor=self.owner,
            stock_item=self.stock,
            on_hand_delta=2,
            damaged_delta=0,
            reason_code="supplier_receipt",
            reference_type="test",
            reference_id="receipt-1",
            idempotency_key="receipt-idempotent-1",
            source_label="test",
            source_timestamp=timezone.now(),
        )
        replay = adjust_inventory(
            actor=self.owner,
            stock_item=self.stock,
            on_hand_delta=2,
            damaged_delta=0,
            reason_code="supplier_receipt",
            reference_type="test",
            reference_id="receipt-1",
            idempotency_key="receipt-idempotent-1",
            source_label="test",
            source_timestamp=timezone.now(),
        )
        self.assertEqual(first.id, replay.id)
        with self.assertRaisesRegex(MarketplaceError, "another payload"):
            adjust_inventory(
                actor=self.owner,
                stock_item=self.stock,
                on_hand_delta=3,
                damaged_delta=0,
                reason_code="supplier_receipt",
                reference_type="test",
                reference_id="receipt-1",
                idempotency_key="receipt-idempotent-1",
                source_label="test",
                source_timestamp=timezone.now(),
            )

    def test_inventory_never_becomes_negative_or_breaks_reservation(self) -> None:
        self.stock.reserved = 10
        self.stock.save(update_fields=("reserved", "updated_at"))
        with self.assertRaisesRegex(MarketplaceError, "reservation"):
            adjust_inventory(
                actor=self.owner,
                stock_item=self.stock,
                on_hand_delta=-35,
                damaged_delta=0,
                reason_code="cycle_count",
                reference_type="test",
                reference_id="count-1",
                idempotency_key="count-reservation-1",
                source_label="test",
                source_timestamp=timezone.now(),
            )

    def test_inventory_journal_is_immutable_and_matches_balance(self) -> None:
        entry = self.stock.journal.first()
        assert entry is not None
        entry.reference_id = "tampered"
        with self.assertRaisesRegex(ValueError, "immutable"):
            entry.save()
        self.assertTrue(inventory_invariant(self.stock))

    def test_unknown_feed_sku_enters_gap_queue_and_replay_is_idempotent(self) -> None:
        feed = self.seller.feeds.get()
        rows = [
            {
                "external_sku": "SYN-TEST-UNKNOWN-1",
                "product_name": "Synthetic unknown",
                "warehouse_code": self.offer.warehouse.code,
                "on_hand": 1,
                "sale_minor": 100,
                "currency": "IRR",
                "authorization": "must be redacted",
            }
        ]
        run = ingest_feed_rows(
            feed=feed,
            actor=self.owner,
            rows=rows,
            idempotency_key="unknown-feed-1",
        )
        replay = ingest_feed_rows(
            feed=feed,
            actor=self.owner,
            rows=rows,
            idempotency_key="unknown-feed-1",
        )
        self.assertEqual(run.id, replay.id)
        self.assertEqual(run.gap_rows, 1)
        gap = run.gaps.get()
        self.assertEqual(gap.source_payload["authorization"], "[REDACTED]")

    def test_feed_idempotency_key_cannot_bind_different_payload(self) -> None:
        feed = self.seller.feeds.get()
        ingest_feed_rows(
            feed=feed,
            actor=self.owner,
            rows=[{"external_sku": "SYN-A"}],
            idempotency_key="feed-key-conflict",
        )
        with self.assertRaisesRegex(MarketplaceError, "different rows"):
            ingest_feed_rows(
                feed=feed,
                actor=self.owner,
                rows=[{"external_sku": "SYN-B"}],
                idempotency_key="feed-key-conflict",
            )

    def test_price_and_inventory_history_keep_source_and_timestamp(self) -> None:
        price = self.offer.prices.get(status=OfferPrice.Status.ACTIVE)
        self.assertTrue(price.source_label)
        self.assertIsNotNone(price.observed_at)
        self.assertGreaterEqual(PriceHistory.objects.filter(price=price).count(), 2)
        entry = self.stock.journal.first()
        assert entry is not None
        self.assertTrue(entry.source_label)
        self.assertIsNotNone(entry.source_timestamp)

    def test_price_creator_cannot_approve_own_price(self) -> None:
        price = self.offer.prices.get(status=OfferPrice.Status.ACTIVE)
        price.status = OfferPrice.Status.PENDING_REVIEW
        price.save(update_fields=("status", "updated_at"))
        with self.assertRaisesRegex(MarketplaceError, "creator"):
            review_price(price=price, reviewer=self.owner, approve=True, note="self review")

    def test_applicant_cannot_review_own_application(self) -> None:
        application = self.seller.application
        application.status = SellerApplication.Status.UNDER_REVIEW
        application.save(update_fields=("status", "updated_at"))
        with self.assertRaisesRegex(MarketplaceError, "own application"):
            review_application(
                application=application,
                reviewer=self.owner,
                decision="approve",
                reason="invalid self review",
            )

    def test_suspension_immediately_cuts_purchaseability_and_access(self) -> None:
        before = offer_public_payload(self.offer)
        self.assertTrue(before["purchaseable"])
        suspend_seller(seller=self.seller, actor=self.verifier, reason="Synthetic incident test")
        self.offer.refresh_from_db()
        self.assertEqual(self.offer.status, Offer.Status.SUSPENDED)
        self.assertFalse(offer_public_payload(self.offer)["purchaseable"])
        self.assertFalse(
            RoleAssignment.objects.filter(
                user=self.owner, scope_id=str(self.seller.id), suspended_at__isnull=True
            ).exists()
        )

    def test_suspended_seller_can_appeal_after_operational_access_is_cut(self) -> None:
        suspend_seller(seller=self.seller, actor=self.verifier, reason="Synthetic incident test")
        self.authenticate(self.owner)
        response = self.client.post(
            reverse("seller-appeals"),
            {
                "seller_id": str(self.seller.id),
                "reason": "The seller requests an independent review with corrective evidence.",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["status"], "open")

    def test_stale_price_or_stock_is_not_purchaseable(self) -> None:
        self.stock.freshness_expires_at = timezone.now() - timezone.timedelta(seconds=1)
        self.stock.save(update_fields=("freshness_expires_at", "updated_at"))
        payload = offer_public_payload(self.offer)
        self.assertFalse(payload["purchaseable"])
        self.assertIn("inventory_missing_or_stale", payload["unavailable_reasons"])

    def test_commerce_summary_is_seller_aggregated_without_sensitive_data(self) -> None:
        summary = commerce_summary([str(self.offer.sku.product_id)])
        product = summary[str(self.offer.sku.product_id)]
        self.assertEqual(product["offer_count"], 1)
        self.assertEqual(product["seller_count"], 1)
        self.assertEqual(product["price_min"], 4_500_000)
        self.assertNotIn("seller_id", product)

    def test_search_filter_and_sort_use_live_phase_four_commerce_projection(self) -> None:
        response = search_products(query="", filters={"in_stock": True}, sort="price_asc")
        result = next(
            item for item in response.results if item["slug"] == self.offer.sku.product.slug
        )
        self.assertEqual(result["price_min"], 4_500_000)
        self.assertTrue(result["in_stock"])
        self.assertEqual(result["seller_count"], 1)
        self.assertTrue(response.capabilities["price"])
        self.assertTrue(response.capabilities["inventory"])

    def test_dashboard_does_not_fabricate_phase_five_financials(self) -> None:
        payload = dashboard_payload(self.seller)
        self.assertIsNone(payload["financial_metrics"])
        self.assertIn("فاز ۵", payload["financial_notice"])

    def test_seller_dashboard_api_uses_trusted_membership_scope(self) -> None:
        self.authenticate(self.owner)
        response = self.client.get(
            reverse("seller-dashboard"), HTTP_X_SELLER_ID=str(self.seller.id)
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["seller"]["id"], str(self.seller.id))

    def test_seller_requests_brand_without_mutating_master_catalog(self) -> None:
        self.authenticate(self.owner)
        response = self.client.post(
            reverse("seller-catalog-change-requests"),
            {
                "request_type": "brand",
                "brand_name": "Synthetic requested brand",
                "reason": "Seller has verifiable authorization evidence to submit.",
                "source_url": "https://example.invalid/brand-evidence",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        gap = CatalogOfferGap.objects.get(pk=response.json()["id"])
        self.assertIsNone(gap.feed_run_id)
        self.assertEqual(gap.source_payload["request_type"], "brand")
        self.assertEqual(gap.status, CatalogOfferGap.Status.OPEN)
        self.assertFalse(SKU.objects.filter(name="Synthetic requested brand").exists())


class InventoryConcurrencyTests(TransactionTestCase):
    reset_sequences = True

    def setUp(self) -> None:
        if connection.vendor != "postgresql":
            self.skipTest("Row-lock concurrency proof runs against PostgreSQL in CI")
        call_command("seed_phase_one", verbosity=0)
        call_command("seed_phase_two", with_demo=True, verbosity=0)
        call_command("seed_phase_four", with_demo=True, verbosity=0)

    def test_concurrent_adjustments_serialize_without_lost_update(self) -> None:
        stock = StockItem.objects.get(warehouse__seller__slug="lumera-demo-seller")
        owner_id = stock.warehouse.seller.owner_id
        initial = stock.on_hand
        barrier = threading.Barrier(2)
        errors: list[Exception] = []

        def worker(position: int) -> None:
            close_old_connections()
            try:
                local_stock = StockItem.objects.get(pk=stock.id)
                actor = User.objects.get(pk=owner_id)
                barrier.wait(timeout=10)
                adjust_inventory(
                    actor=actor,
                    stock_item=local_stock,
                    on_hand_delta=1,
                    damaged_delta=0,
                    reason_code="supplier_receipt",
                    reference_type="concurrency_test",
                    reference_id=str(position),
                    idempotency_key=f"concurrent-adjustment-{position}-{uuid.uuid4()}",
                    source_label="Phase 4 concurrency test",
                    source_timestamp=timezone.now(),
                )
            except Exception as error:  # pragma: no cover - reported by assertion
                errors.append(error)
            finally:
                close_old_connections()

        threads = [threading.Thread(target=worker, args=(position,)) for position in (1, 2)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=20)
        self.assertFalse(errors)
        stock.refresh_from_db()
        self.assertEqual(stock.on_hand, initial + 2)
        self.assertTrue(inventory_invariant(stock))
        self.assertEqual(
            InventoryJournal.objects.filter(
                stock_item=stock, reference_type="concurrency_test"
            ).count(),
            2,
        )
