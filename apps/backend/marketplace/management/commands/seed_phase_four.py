from __future__ import annotations

import hashlib
import json
from datetime import timedelta
from pathlib import Path
from typing import Any

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from catalog.models import SKU
from iam.models import Role, RoleAssignment, User
from marketplace.models import (
    AuthenticityEvidence,
    CatalogOfferGap,
    Offer,
    OfferPrice,
    PriceGuardrail,
    Seller,
    SellerApplication,
    SellerCapability,
    SellerDocument,
    SellerFeed,
    StockItem,
    Warehouse,
)
from marketplace.services import (
    INVENTORY_REASON_CODES,
    REQUIRED_DOCUMENTS,
    activate_offer,
    adjust_inventory,
    attach_application_document,
    create_application,
    create_offer,
    ensure_stock,
    grant_capability,
    review_application,
    review_document,
    review_price,
    schedule_price,
    submit_application,
)
from uploads.models import QuarantinedUpload


def data_dir() -> Path:
    return settings.BASE_DIR.parents[1] / "data" / "phase-4"


def load_json(name: str) -> Any:
    path = data_dir() / name
    if not path.is_file():
        raise CommandError(f"Required Phase 4 data file is missing: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


class Command(BaseCommand):
    help = "Seed governed Phase 4 seller, offer and inventory reference and demo data."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--with-demo", action="store_true")
        parser.add_argument("--check", action="store_true")

    @transaction.atomic
    def handle(self, *args: Any, **options: Any) -> None:
        checklist = load_json("kyb_checklist.json")
        contracts = load_json("contract_registry.json")
        guardrails = load_json("price_guardrails.json")
        reasons = load_json("inventory_reason_codes.json")
        feed_schema = load_json("seller_feed_schema.json")
        demo = load_json("demo_marketplace.json")
        if options["check"]:
            self._check(
                checklist,
                contracts,
                guardrails,
                reasons,
                feed_schema,
                demo,
                options["with_demo"],
            )
            self.stdout.write(self.style.SUCCESS("Phase 4 seed state is complete."))
            return

        contract = contracts[0]
        if (
            contract["version"] != settings.SELLER_CONTRACT_VERSION
            or contract["sha256"] != settings.SELLER_CONTRACT_SHA256
        ):
            raise CommandError("Phase 4 contract registry differs from server acceptance policy")
        for item in guardrails:
            PriceGuardrail.objects.update_or_create(
                scope_type=item["scope_type"],
                scope_id=item["scope_id"],
                currency=item["currency"],
                defaults={
                    "min_minor": item["min_minor"],
                    "max_minor": item["max_minor"],
                    "max_discount_bps": item["max_discount_bps"],
                    "max_change_bps": item["max_change_bps"],
                    "source_label": item["source_label"],
                    "active": True,
                },
            )
        if options["with_demo"]:
            self._seed_demo(demo, feed_schema)
        self.stdout.write(
            self.style.SUCCESS(
                f"Phase 4 seeded: {len(guardrails)} guardrails, {len(reasons)} reason codes, "
                f"KYB {checklist['version']} and feed schema {feed_schema['version']}."
            )
        )

    def _user(self, email: str) -> User:
        user, _ = User.objects.get_or_create(
            email=email,
            defaults={"is_active": True, "status": User.Status.ACTIVE, "is_staff": True},
        )
        user.set_unusable_password()
        user.save(update_fields=("password",))
        return user

    def _upload(self, owner: User, document_type: str) -> QuarantinedUpload:
        checksum = hashlib.sha256(f"phase4:{document_type}".encode()).hexdigest()
        upload, _ = QuarantinedUpload.objects.update_or_create(
            owner=owner,
            sha256=checksum,
            purpose="seller_kyb",
            defaults={
                "file": f"quarantine/synthetic/{document_type}.pdf",
                "original_name": f"SYN-{document_type}.pdf",
                "declared_content_type": "application/pdf",
                "detected_content_type": "application/pdf",
                "size_bytes": 128,
                "status": QuarantinedUpload.Status.CLEAN,
                "scanned_at": timezone.now(),
                "rejection_reason": "",
            },
        )
        return upload

    def _seed_demo(self, fixture: dict[str, Any], feed_schema: dict[str, Any]) -> None:
        now = timezone.now()
        applicant = self._user("phase4-seller@example.invalid")
        verifier = self._user("phase4-verifier@example.invalid")
        price_reviewer = self._user("phase4-price-reviewer@example.invalid")
        RoleAssignment.objects.get_or_create(
            user=applicant,
            role=Role.objects.get(code="seller_applicant"),
            scope_type="global",
            scope_id="*",
            defaults={"reason": "Phase 4 synthetic seller application"},
        )
        seller_data = fixture["seller"]
        application = SellerApplication.objects.filter(applicant=applicant).first()
        if application is None:
            application = create_application(
                applicant=applicant,
                legal_type=seller_data["legal_type"],
                display_name=seller_data["display_name"],
                registration_country=seller_data["registration_country"],
                sensitive_payload={
                    "registration_number": seller_data["registration_number"],
                    "tax_id": seller_data["tax_id"],
                    "legal_name": seller_data["legal_name"],
                    "beneficial_owners": [{"name": "SYNTHETIC PERSON", "ownership_bps": 10000}],
                },
                requested_scopes=[
                    {
                        "scope_type": fixture["catalog"]["capability_scope"],
                        "sku_code": fixture["catalog"]["sku_code"],
                    }
                ],
            )
        for document_type in sorted(REQUIRED_DOCUMENTS[application.legal_type]):
            document = application.documents.filter(document_type=document_type).first()
            if document is None:
                document = attach_application_document(
                    application=application,
                    actor=applicant,
                    upload=self._upload(applicant, document_type),
                    document_type=document_type,
                    issuer="Synthetic Fixture Authority",
                    reference=f"SYN-{document_type}-001",
                    issued_at=timezone.localdate(),
                    expires_at=timezone.localdate() + timedelta(days=730),
                )
            if document.status != SellerDocument.Status.VERIFIED:
                review_document(
                    document=document,
                    reviewer=verifier,
                    approve=True,
                    note="Synthetic acceptance fixture verified",
                )
        if application.status in (
            SellerApplication.Status.DRAFT,
            SellerApplication.Status.NEEDS_INFO,
            SellerApplication.Status.REVALIDATION_DUE,
        ):
            application = submit_application(
                application=application,
                actor=applicant,
                contract_version=settings.SELLER_CONTRACT_VERSION,
                contract_hash=settings.SELLER_CONTRACT_SHA256,
            )
        seller = Seller.objects.filter(application=application).first()
        if seller is None:
            application, seller = review_application(
                application=application,
                reviewer=verifier,
                decision="approve",
                reason="Synthetic KYB fixture passed",
            )
        assert seller is not None
        seller.slug = seller_data["slug"]
        seller.status = Seller.Status.APPROVED
        seller.valid_until = now + timedelta(days=365)
        seller.suspension_reason = ""
        seller.save(
            update_fields=("slug", "status", "valid_until", "suspension_reason", "updated_at")
        )
        seller.documents.update(
            status=SellerDocument.Status.VERIFIED,
            expires_at=timezone.localdate() + timedelta(days=730),
        )
        seller.contracts.update(active=True, valid_to=now + timedelta(days=365))
        sku = SKU.objects.select_related("product__category", "product__brand").get(
            code=fixture["catalog"]["sku_code"], published_revision__isnull=False
        )
        source_document = seller.documents.get(
            document_type=SellerDocument.DocumentType.SOURCE_OF_GOODS
        )
        evidence, _ = AuthenticityEvidence.objects.update_or_create(
            seller=seller,
            evidence_type=AuthenticityEvidence.EvidenceType.SOURCE_INVOICE,
            upload=source_document.upload,
            defaults={
                "valid_from": timezone.now() - timedelta(days=1),
                "valid_to": timezone.now() + timedelta(days=365),
                "status": AuthenticityEvidence.Status.VERIFIED,
                "reviewed_by": verifier,
                "reviewed_at": timezone.now(),
                "review_note": "Synthetic source-of-goods evidence",
            },
        )
        capability = SellerCapability.objects.filter(
            seller=seller,
            scope_type=SellerCapability.ScopeType.SKU,
            scope_id=sku.id,
        ).first()
        if capability is None or capability.status != SellerCapability.Status.ACTIVE:
            capability = grant_capability(
                seller=seller,
                reviewer=verifier,
                scope_type=SellerCapability.ScopeType.SKU,
                scope_id=sku.id,
                evidence=evidence,
                valid_to=timezone.now() + timedelta(days=365),
                reason="Synthetic SKU scope verified",
            )
        capability.status = SellerCapability.Status.ACTIVE
        capability.evidence = evidence
        capability.valid_from = now - timedelta(minutes=1)
        capability.valid_to = now + timedelta(days=365)
        capability.save(
            update_fields=("status", "evidence", "valid_from", "valid_to", "updated_at")
        )
        warehouse_data = fixture["warehouse"]
        warehouse, created = Warehouse.objects.get_or_create(
            seller=seller,
            code=warehouse_data["code"],
            defaults={
                "name": warehouse_data["name"],
                "address_encrypted": "",
                "service_zones": warehouse_data["service_zones"],
                "daily_capacity": warehouse_data["daily_capacity"],
                "storage_conditions": warehouse_data["storage_conditions"],
            },
        )
        if created or not warehouse.address_encrypted:
            warehouse.set_address(warehouse_data["address"])
            warehouse.save()
        offer_data = fixture["offer"]
        offer = create_offer(
            actor=applicant,
            seller=seller,
            sku=sku,
            warehouse=warehouse,
            lead_time_hours=offer_data["lead_time_hours"],
            min_order_quantity=1,
            max_order_quantity=10,
            authenticity_policy="تضمین اصالت؛ fixture ساختگی فاز ۴",
            return_policy="سیاست بازگشت نمایشی؛ فاقد خرید واقعی",
            source_label="Phase 4 synthetic offer fixture",
            source_timestamp=now,
        )
        offer.lead_time_hours = offer_data["lead_time_hours"]
        offer.min_order_quantity = 1
        offer.max_order_quantity = 10
        offer.source_timestamp = now
        offer.freshness_expires_at = now + timedelta(hours=settings.OFFER_SOURCE_FRESHNESS_HOURS)
        offer.save(
            update_fields=(
                "lead_time_hours",
                "min_order_quantity",
                "max_order_quantity",
                "source_timestamp",
                "freshness_expires_at",
                "updated_at",
            )
        )
        stock = ensure_stock(
            actor=applicant,
            seller=seller,
            warehouse=warehouse,
            sku=sku,
            source_label="Phase 4 synthetic opening balance",
        )
        if not stock.journal.exists():
            adjust_inventory(
                actor=applicant,
                stock_item=stock,
                on_hand_delta=offer_data["opening_stock"],
                damaged_delta=0,
                reason_code="opening_balance",
                reference_type="synthetic_fixture",
                reference_id=fixture["fixture"],
                idempotency_key="phase4-opening-balance-v1",
                source_label="Phase 4 synthetic opening balance",
                source_timestamp=timezone.now(),
            )
        stock.refresh_from_db()
        stock.source_timestamp = now
        stock.freshness_expires_at = now + timedelta(hours=settings.INVENTORY_FRESHNESS_HOURS)
        stock.save(update_fields=("source_timestamp", "freshness_expires_at", "updated_at"))
        price = offer.prices.filter(
            status__in=(OfferPrice.Status.ACTIVE, OfferPrice.Status.PENDING_REVIEW)
        ).first()
        if price is None:
            price = schedule_price(
                actor=applicant,
                offer=offer,
                list_minor=offer_data["list_minor"],
                sale_minor=offer_data["sale_minor"],
                tax_minor=offer_data["tax_minor"],
                currency=offer_data["currency"],
                starts_at=timezone.now() - timedelta(minutes=1),
                ends_at=None,
                source_label="Phase 4 synthetic price fixture",
                observed_at=timezone.now(),
            )
        if price.status == OfferPrice.Status.PENDING_REVIEW:
            review_price(
                price=price,
                reviewer=price_reviewer,
                approve=True,
                note="Synthetic price and guardrail reviewed",
            )
        price.refresh_from_db()
        price.observed_at = now
        if price.starts_at > now:
            price.starts_at = now - timedelta(minutes=1)
        if price.ends_at is not None and price.ends_at <= now:
            price.ends_at = None
        price.save(update_fields=("observed_at", "starts_at", "ends_at", "updated_at"))
        offer.refresh_from_db()
        if offer.status != Offer.Status.ACTIVE:
            activate_offer(
                offer=offer,
                reviewer=price_reviewer,
                note="Synthetic offer controls passed",
            )
        feed, _ = SellerFeed.objects.update_or_create(
            seller=seller,
            name="Synthetic inventory API",
            defaults={
                "kind": SellerFeed.Kind.API,
                "status": SellerFeed.Status.ACTIVE,
                "mapping": feed_schema,
                "credentials_reference": "secret-manager://synthetic/phase4-feed",
                "endpoint_host": "feed.example.invalid",
                "freshness_sla_minutes": 60,
                "last_success_at": timezone.now(),
            },
        )
        CatalogOfferGap.objects.get_or_create(
            seller=seller,
            external_sku=fixture["unknown_sku_fixture"],
            defaults={
                "barcode": "",
                "product_name": "قلم آرایشی کاملاً ساختگی و ناشناخته",
                "source_payload": {"fixture": fixture["fixture"], "feed_id": str(feed.id)},
                "due_at": timezone.now() + timedelta(hours=settings.MARKETPLACE_GAP_SLA_HOURS),
            },
        )

    def _check(
        self,
        checklist: dict[str, Any],
        contracts: list[dict[str, Any]],
        guardrails: list[dict[str, Any]],
        reasons: list[dict[str, Any]],
        feed_schema: dict[str, Any],
        demo: dict[str, Any],
        with_demo: bool,
    ) -> None:
        if set(checklist["company"]) != REQUIRED_DOCUMENTS[SellerApplication.LegalType.COMPANY]:
            raise CommandError("Company KYB checklist does not match enforced document policy")
        if (
            set(checklist["individual"])
            != REQUIRED_DOCUMENTS[SellerApplication.LegalType.INDIVIDUAL]
        ):
            raise CommandError("Individual KYB checklist does not match enforced document policy")
        if {item["code"] for item in reasons} != INVENTORY_REASON_CODES:
            raise CommandError("Inventory reason registry differs from service allowlist")
        if contracts[0]["sha256"] != settings.SELLER_CONTRACT_SHA256:
            raise CommandError("Seller contract hash differs from runtime policy")
        for item in guardrails:
            if not PriceGuardrail.objects.filter(
                scope_type=item["scope_type"],
                scope_id=item["scope_id"],
                currency=item["currency"],
                active=True,
            ).exists():
                raise CommandError(f"Missing Phase 4 guardrail: {item['currency']}")
        if feed_schema["unknown_identifier_action"] != "catalog_offer_gap":
            raise CommandError("Unknown seller SKU must route to the catalog gap queue")
        if not with_demo:
            return
        seller = Seller.objects.filter(slug=demo["seller"]["slug"]).first()
        if seller is None or seller.status != Seller.Status.APPROVED:
            raise CommandError("Synthetic approved seller fixture is missing")
        offer = seller.offers.filter(
            sku__code=demo["catalog"]["sku_code"], status=Offer.Status.ACTIVE
        ).first()
        if offer is None:
            raise CommandError("Synthetic active offer fixture is missing")
        stock = StockItem.objects.filter(
            warehouse=offer.warehouse, sku=offer.sku, on_hand__gte=1
        ).first()
        if stock is None or not stock.journal.exists():
            raise CommandError("Synthetic inventory ledger fixture is missing")
        if not seller.catalog_gaps.filter(
            external_sku=demo["unknown_sku_fixture"], status=CatalogOfferGap.Status.OPEN
        ).exists():
            raise CommandError("Synthetic unknown SKU gap fixture is missing")
