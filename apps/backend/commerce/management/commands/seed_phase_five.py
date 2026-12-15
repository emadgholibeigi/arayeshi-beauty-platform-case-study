from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from commerce.models import (
    BundleDefinition,
    GiftWrapOption,
    PickupPoint,
    PreorderCampaign,
    Promotion,
    SampleRule,
    ShippingRate,
    ShippingService,
    ShippingZone,
)
from core.crypto import encrypt_text, stable_hash
from iam.models import Identity, User
from marketplace.models import (
    AuthenticityEvidence,
    InventoryJournal,
    Offer,
    OfferPrice,
    PriceHistory,
    Seller,
    SellerApplication,
    SellerCapability,
    SellerContract,
    SellerDocument,
    SellerMember,
    StockItem,
    Warehouse,
)
from uploads.models import QuarantinedUpload


def data_dir() -> Path:
    return settings.BASE_DIR.parents[1] / "data" / "phase-5"


def load_json(name: str) -> Any:
    path = data_dir() / name
    if not path.is_file():
        raise CommandError(f"Required Phase 5 data file is missing: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


class Command(BaseCommand):
    help = "Seed governed Phase 5 shipping, pricing, promotion and sandbox commerce data."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--with-demo", action="store_true")
        parser.add_argument("--check", action="store_true")

    @transaction.atomic
    def handle(self, *args: Any, **options: Any) -> None:
        shipping = load_json("shipping_registry.json")
        promotions = load_json("promotion_registry.json")
        composition = load_json("commerce_compositions.json")
        legal = load_json("legal_documents.json")
        rules = load_json("rule_registry.json")
        load_json("uat_scenarios.json")
        if options["check"]:
            self._check(shipping, promotions, composition, legal, rules, options["with_demo"])
            self.stdout.write(self.style.SUCCESS("Phase 5 seed state is complete."))
            return
        self._validate_policy(legal, rules)
        now = timezone.now()
        effective_from = datetime(2026, 1, 1, tzinfo=UTC)
        zones: dict[str, ShippingZone] = {}
        for item in shipping["zones"]:
            zone, _ = ShippingZone.objects.update_or_create(
                code=item["code"],
                defaults={
                    "name": item["name"],
                    "country_code": item["country_code"],
                    "region_codes": item["region_codes"],
                    "excluded_region_codes": item["excluded_region_codes"],
                    "postal_prefixes": item["postal_prefixes"],
                    "active": True,
                    "source_label": shipping["source_label"],
                    "source_timestamp": now,
                },
            )
            zones[zone.code] = zone
        services: dict[str, ShippingService] = {}
        for item in shipping["services"]:
            service, _ = ShippingService.objects.update_or_create(
                code=item["code"],
                defaults={
                    "name": item["name"],
                    "provider": item["provider"],
                    "kind": item["kind"],
                    "status": ShippingService.Status.ACTIVE,
                    "minimum_hours": item["minimum_hours"],
                    "maximum_hours": item["maximum_hours"],
                    "source_label": shipping["source_label"],
                    "source_timestamp": now,
                },
            )
            services[service.code] = service
        for item in shipping["rates"]:
            ShippingRate.objects.update_or_create(
                service=services[item["service"]],
                zone=zones[item["zone"]],
                seller=None,
                currency=item["currency"],
                starts_at=effective_from,
                defaults={
                    "base_minor": item["base_minor"],
                    "per_item_minor": item["per_item_minor"],
                    "free_above_minor": item["free_above_minor"],
                    "cutoff_hour_local": item["cutoff_hour_local"],
                    "weekday_mask": item["weekday_mask"],
                    "ends_at": now + timedelta(days=365),
                    "active": True,
                    "source_label": shipping["source_label"],
                },
            )
        for item in shipping["pickup_points"]:
            point = PickupPoint.objects.filter(code=item["code"]).first() or PickupPoint(
                code=item["code"]
            )
            point.name = item["name"]
            point.zone = zones[item["zone"]]
            point.city = item["city"]
            point.hours = item["hours"]
            point.daily_capacity = item["daily_capacity"]
            point.hold_hours = item["hold_hours"]
            point.status = PickupPoint.Status.ACTIVE
            point.set_address(item["address"])
            point.save()
        if options["with_demo"]:
            self._seed_demo(promotions, composition)
        self.stdout.write(
            self.style.SUCCESS(
                f"Phase 5 seeded: {len(zones)} zone(s), {len(services)} service(s), "
                f"{len(promotions['promotions']) if options['with_demo'] else 0} promotion(s)."
            )
        )

    def _seed_demo(
        self,
        registry: dict[str, Any],
        composition: dict[str, Any],
    ) -> None:
        now = timezone.now()
        reviewer = User.objects.filter(is_staff=True).order_by("date_joined").first()
        if reviewer is None:
            reviewer = User.objects.create_user(
                email="phase5-commerce-admin@example.invalid",
                password=None,
                is_staff=True,
            )
        for item in registry["promotions"]:
            coupon = item.pop("coupon_code", None)
            Promotion.objects.update_or_create(
                code=item["code"],
                defaults={
                    **item,
                    "coupon_code_hash": (
                        stable_hash(coupon, purpose="promotion-coupon") if coupon else None
                    ),
                    "starts_at": now - timedelta(days=1),
                    "ends_at": now + timedelta(days=365),
                    "status": Promotion.Status.ACTIVE,
                    "created_by": reviewer,
                    "reviewed_by": reviewer,
                    "reviewed_at": now,
                },
            )
        offer = (
            Offer.objects.select_related("sku")
            .filter(sku__code=composition["sku_code"], status=Offer.Status.ACTIVE)
            .first()
        )
        if offer is None:
            raise CommandError("Run Phase 4 demo seed before Phase 5 demo seed")
        self._seed_second_seller(offer, composition["second_seller"], reviewer)
        bundle_data = composition["bundle"]
        BundleDefinition.objects.update_or_create(
            code=bundle_data["code"],
            defaults={
                "name": bundle_data["name"],
                "components": [{"sku_id": str(offer.sku_id), "quantity": bundle_data["quantity"]}],
                "discount_bps": bundle_data["discount_bps"],
                "status": BundleDefinition.Status.ACTIVE,
                "starts_at": now - timedelta(days=1),
                "ends_at": now + timedelta(days=365),
                "source_label": composition["fixture"],
            },
        )
        sample = composition["sample"]
        SampleRule.objects.update_or_create(
            code=sample["code"],
            defaults={
                "gift_offer": offer,
                "minimum_subtotal_minor": sample["minimum_subtotal_minor"],
                "currency": sample["currency"],
                "quantity": sample["quantity"],
                "rules": sample["rules"],
                "starts_at": now - timedelta(days=1),
                "ends_at": now + timedelta(days=365),
                "active": True,
                "source_label": composition["fixture"],
            },
        )
        gift = composition["gift_wrap"]
        GiftWrapOption.objects.update_or_create(
            code=gift["code"],
            defaults={**gift, "active": True, "source_label": composition["fixture"]},
        )
        preorder = composition["preorder"]
        PreorderCampaign.objects.update_or_create(
            offer=offer,
            defaults={
                "capacity": preorder["capacity"],
                "promised_from": timezone.localdate()
                + timedelta(days=preorder["promised_from_days"]),
                "promised_until": timezone.localdate()
                + timedelta(days=preorder["promised_until_days"]),
                "payment_policy": preorder["payment_policy"],
                "cancellation_policy": preorder["cancellation_policy"],
                "starts_at": now - timedelta(days=1),
                "ends_at": now + timedelta(days=365),
                "status": PreorderCampaign.Status.ACTIVE,
            },
        )

    def _seed_second_seller(
        self, source_offer: Offer, fixture: dict[str, Any], reviewer: User
    ) -> Offer:
        existing = Offer.objects.filter(seller__slug=fixture["slug"], sku=source_offer.sku).first()
        if existing:
            now = timezone.now()
            seller = existing.seller
            owner_email = "phase5-second-seller@example.invalid"
            if not seller.owner.identities.filter(kind=Identity.Kind.EMAIL).exists():
                Identity.create_verified(
                    user=seller.owner,
                    kind=Identity.Kind.EMAIL,
                    value=owner_email,
                    primary=True,
                )
                seller.owner.email = encrypt_text(owner_email)
                seller.owner.save(update_fields=("email",))
            seller.status = Seller.Status.APPROVED
            seller.valid_until = now + timedelta(days=365)
            seller.suspension_reason = ""
            seller.save(update_fields=("status", "valid_until", "suspension_reason", "updated_at"))
            seller.documents.update(
                status=SellerDocument.Status.VERIFIED,
                expires_at=timezone.localdate() + timedelta(days=730),
            )
            seller.contracts.update(active=True, valid_to=now + timedelta(days=365))
            seller.authenticity_evidence.update(
                status=AuthenticityEvidence.Status.VERIFIED,
                valid_from=now - timedelta(days=1),
                valid_to=now + timedelta(days=365),
            )
            seller.capabilities.update(
                status=SellerCapability.Status.ACTIVE,
                valid_from=now - timedelta(minutes=1),
                valid_to=now + timedelta(days=365),
            )
            existing.status = Offer.Status.ACTIVE
            existing.source_timestamp = now
            existing.freshness_expires_at = now + timedelta(
                hours=settings.OFFER_SOURCE_FRESHNESS_HOURS
            )
            existing.save(
                update_fields=(
                    "status",
                    "source_timestamp",
                    "freshness_expires_at",
                    "updated_at",
                )
            )
            price = existing.prices.filter(status=OfferPrice.Status.ACTIVE).first()
            if price is not None:
                price.observed_at = now
                if price.starts_at > now:
                    price.starts_at = now - timedelta(minutes=1)
                if price.ends_at is not None and price.ends_at <= now:
                    price.ends_at = None
                price.save(update_fields=("observed_at", "starts_at", "ends_at", "updated_at"))
            stock = StockItem.objects.filter(warehouse=existing.warehouse, sku=existing.sku).first()
            if stock is not None:
                stock.source_timestamp = now
                stock.freshness_expires_at = now + timedelta(
                    hours=settings.INVENTORY_FRESHNESS_HOURS
                )
                stock.save(update_fields=("source_timestamp", "freshness_expires_at", "updated_at"))
            return existing
        now = timezone.now()
        email = "phase5-second-seller@example.invalid"
        identity = (
            Identity.objects.filter(
                kind=Identity.Kind.EMAIL,
                value_hash=Identity.lookup_hash(Identity.Kind.EMAIL, email),
            )
            .select_related("user")
            .first()
        )
        owner = (
            identity.user
            if identity is not None
            else User.objects.create_user(
                email=email,
                password=None,
                is_active=True,
                status=User.Status.ACTIVE,
                is_staff=True,
            )
        )
        owner.set_unusable_password()
        owner.save(update_fields=("password",))
        application = SellerApplication.objects.create(
            applicant=owner,
            legal_type=SellerApplication.LegalType.COMPANY,
            display_name=fixture["display_name"],
            registration_country="ZZ",
            status=SellerApplication.Status.APPROVED,
            contract_version=settings.SELLER_CONTRACT_VERSION,
            contract_hash=settings.SELLER_CONTRACT_SHA256,
            contract_accepted_at=now,
            submitted_at=now,
            reviewed_by=reviewer,
            reviewed_at=now,
            decision_reason="Synthetic Phase 5 multi-seller UAT fixture",
        )
        application.set_sensitive_payload(
            {
                "registration_number": "SYN-P5-SECOND-REG",
                "tax_id": "SYN-P5-SECOND-TAX",
                "legal_name": "Synthetic Phase Five Second Seller LLC",
            }
        )
        application.save()
        seller = Seller.objects.create(
            application=application,
            owner=owner,
            display_name=fixture["display_name"],
            slug=fixture["slug"],
            legal_type=SellerApplication.LegalType.COMPANY,
            registration_country="ZZ",
            status=Seller.Status.APPROVED,
            risk_tier=Seller.RiskTier.LOW,
            approved_by=reviewer,
            approved_at=now,
            valid_until=now + timedelta(days=365),
        )
        source_document: SellerDocument | None = None
        required = (
            SellerDocument.DocumentType.REGISTRATION,
            SellerDocument.DocumentType.TAX,
            SellerDocument.DocumentType.BANK,
            SellerDocument.DocumentType.BENEFICIAL_OWNER,
            SellerDocument.DocumentType.SOURCE_OF_GOODS,
        )
        for document_type in required:
            checksum = hashlib.sha256(f"phase5:second:{document_type}".encode()).hexdigest()
            upload = QuarantinedUpload.objects.create(
                owner=owner,
                file=f"quarantine/synthetic/phase5-second-{document_type}.pdf",
                original_name=f"SYN-P5-{document_type}.pdf",
                declared_content_type="application/pdf",
                detected_content_type="application/pdf",
                size_bytes=128,
                sha256=checksum,
                purpose="seller_kyb",
                status=QuarantinedUpload.Status.CLEAN,
                scanned_at=now,
            )
            document = SellerDocument.objects.create(
                application=application,
                seller=seller,
                upload=upload,
                document_type=document_type,
                issuer="Synthetic Fixture Authority",
                reference_hash=checksum,
                issued_at=timezone.localdate(),
                expires_at=timezone.localdate() + timedelta(days=730),
                status=SellerDocument.Status.VERIFIED,
                verified_by=reviewer,
                verified_at=now,
            )
            if document_type == SellerDocument.DocumentType.SOURCE_OF_GOODS:
                source_document = document
        SellerContract.objects.create(
            seller=seller,
            code="marketplace-master",
            version=settings.SELLER_CONTRACT_VERSION,
            content_hash=settings.SELLER_CONTRACT_SHA256,
            accepted_by=owner,
            accepted_at=now,
            valid_from=now - timedelta(minutes=1),
            valid_to=now + timedelta(days=365),
            active=True,
        )
        assert source_document is not None
        evidence = AuthenticityEvidence.objects.create(
            seller=seller,
            evidence_type=AuthenticityEvidence.EvidenceType.SOURCE_INVOICE,
            upload=source_document.upload,
            valid_from=now - timedelta(days=1),
            valid_to=now + timedelta(days=365),
            status=AuthenticityEvidence.Status.VERIFIED,
            reviewed_by=reviewer,
            reviewed_at=now,
            review_note="Synthetic Phase 5 source evidence",
        )
        SellerCapability.objects.create(
            seller=seller,
            scope_type=SellerCapability.ScopeType.SKU,
            scope_id=source_offer.sku_id,
            status=SellerCapability.Status.ACTIVE,
            evidence=evidence,
            valid_from=now - timedelta(minutes=1),
            valid_to=now + timedelta(days=365),
            approved_by=reviewer,
            approved_at=now,
            decision_reason="Synthetic Phase 5 multi-seller UAT scope",
        )
        SellerMember.objects.create(
            seller=seller,
            user=owner,
            role=SellerMember.Role.OWNER,
            active=True,
            accepted_at=now,
        )
        warehouse = Warehouse(
            seller=seller,
            code=fixture["warehouse_code"],
            name="انبار دوم ساختگی",
            service_zones=["syn-ir-tehran"],
            daily_capacity=100,
            storage_conditions=["dry", "15-25c"],
            status=Warehouse.Status.ACTIVE,
        )
        warehouse.set_address({"country": "ZZ", "city": "Synthetic City"})
        warehouse.save()
        offer = Offer.objects.create(
            seller=seller,
            sku=source_offer.sku,
            warehouse=warehouse,
            status=Offer.Status.ACTIVE,
            lead_time_hours=fixture["lead_time_hours"],
            min_order_quantity=1,
            max_order_quantity=10,
            authenticity_policy="Synthetic Phase 5 verified source fixture",
            return_policy="Synthetic Phase 5 return policy fixture",
            source_label="Synthetic Phase 5 multi-seller fixture",
            source_timestamp=now,
            freshness_expires_at=now + timedelta(hours=settings.OFFER_SOURCE_FRESHNESS_HOURS),
            created_by=owner,
            reviewed_by=reviewer,
            reviewed_at=now,
        )
        price = OfferPrice.objects.create(
            offer=offer,
            list_minor=fixture["list_minor"],
            sale_minor=fixture["sale_minor"],
            tax_minor=0,
            currency="IRR",
            starts_at=now - timedelta(minutes=1),
            funding="seller",
            source_label="Synthetic Phase 5 multi-seller fixture",
            observed_at=now,
            status=OfferPrice.Status.ACTIVE,
            outlier_status=OfferPrice.OutlierStatus.APPROVED,
            created_by=owner,
            reviewed_by=reviewer,
            reviewed_at=now,
        )
        PriceHistory.objects.create(
            offer=offer,
            price=price,
            event_type="approved",
            list_minor=price.list_minor,
            sale_minor=price.sale_minor,
            currency=price.currency,
            valid_at=now,
            source_label=price.source_label,
            actor=reviewer,
        )
        stock = StockItem.objects.create(
            warehouse=warehouse,
            sku=source_offer.sku,
            on_hand=fixture["opening_stock"],
            source_label="Synthetic Phase 5 multi-seller opening balance",
            source_timestamp=now,
            freshness_expires_at=now + timedelta(hours=settings.INVENTORY_FRESHNESS_HOURS),
        )
        InventoryJournal.objects.create(
            stock_item=stock,
            event_type=InventoryJournal.EventType.OPENING,
            on_hand_delta=fixture["opening_stock"],
            on_hand_after=fixture["opening_stock"],
            reserved_after=0,
            damaged_after=0,
            available_after=fixture["opening_stock"],
            reason_code="opening_balance",
            reference_type="synthetic_fixture",
            reference_id="SYN-PHASE5-MULTI-SELLER-01",
            idempotency_key="phase5-second-opening-v1",
            source_label="Synthetic Phase 5 multi-seller opening balance",
            source_timestamp=now,
            actor=reviewer,
        )
        return offer

    def _validate_policy(self, legal: list[dict[str, Any]], rules: dict[str, Any]) -> None:
        runtime = {
            "terms_of_sale": (
                settings.CHECKOUT_TERMS_VERSION,
                settings.CHECKOUT_TERMS_SHA256,
            ),
            "privacy": (
                settings.CHECKOUT_PRIVACY_VERSION,
                settings.CHECKOUT_PRIVACY_SHA256,
            ),
            "return_policy": (
                settings.CHECKOUT_RETURN_POLICY_VERSION,
                settings.CHECKOUT_RETURN_POLICY_SHA256,
            ),
        }
        actual = {item["purpose"]: (item["version"], item["sha256"]) for item in legal}
        if actual != runtime:
            raise CommandError("Phase 5 legal registry differs from runtime checkout policy")
        if rules["calculation_version"] != "phase5-v1":
            raise CommandError("Unsupported Phase 5 calculation rule version")
        if any(item["card_data_allowed"] for item in rules["payment_providers"]):
            raise CommandError("Payment registry must never permit full card data")

    def _check(
        self,
        shipping: dict[str, Any],
        promotions: dict[str, Any],
        composition: dict[str, Any],
        legal: list[dict[str, Any]],
        rules: dict[str, Any],
        with_demo: bool,
    ) -> None:
        self._validate_policy(legal, rules)
        for item in shipping["zones"]:
            if not ShippingZone.objects.filter(code=item["code"], active=True).exists():
                raise CommandError(f"Missing Phase 5 shipping zone: {item['code']}")
        for item in shipping["services"]:
            if not ShippingService.objects.filter(
                code=item["code"], status=ShippingService.Status.ACTIVE
            ).exists():
                raise CommandError(f"Missing Phase 5 shipping service: {item['code']}")
        if not ShippingRate.objects.filter(active=True).exists():
            raise CommandError("Phase 5 shipping rates are missing")
        if not with_demo:
            return
        for item in promotions["promotions"]:
            if not Promotion.objects.filter(
                code=item["code"], status=Promotion.Status.ACTIVE
            ).exists():
                raise CommandError(f"Missing Phase 5 promotion: {item['code']}")
        if not BundleDefinition.objects.filter(
            code=composition["bundle"]["code"], status=BundleDefinition.Status.ACTIVE
        ).exists():
            raise CommandError("Phase 5 demo bundle is missing")
        if not SampleRule.objects.filter(code=composition["sample"]["code"], active=True).exists():
            raise CommandError("Phase 5 demo sample rule is missing")
        if not GiftWrapOption.objects.filter(
            code=composition["gift_wrap"]["code"], active=True
        ).exists():
            raise CommandError("Phase 5 demo gift wrap is missing")
        if not PreorderCampaign.objects.filter(status=PreorderCampaign.Status.ACTIVE).exists():
            raise CommandError("Phase 5 demo preorder campaign is missing")
        if not Offer.objects.filter(
            seller__slug=composition["second_seller"]["slug"],
            status=Offer.Status.ACTIVE,
        ).exists():
            raise CommandError("Phase 5 second seller offer fixture is missing")
