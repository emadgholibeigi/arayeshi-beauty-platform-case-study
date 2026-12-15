from __future__ import annotations

import hashlib
import json
import time
from datetime import UTC, datetime, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from catalog.models import (
    SKU,
    Brand,
    CatalogRevision,
    Category,
    ConnectorDefinition,
    EntityCandidate,
    MediaAsset,
    Product,
    ProductMarket,
    RevisionEvidence,
    Source,
    SourceSnapshot,
)
from catalog.services import (
    CatalogEntity,
    content_hash,
    create_revision,
    publish_revision,
    review_revision,
    submit_revision,
)
from catalog.web_data import (
    OPEN_BEAUTY_FACTS_BASE_URL,
    fetch_open_json,
    normalized_record,
    open_beauty_facts_url,
    stable_slug,
)
from iam.models import User

SOURCE_CODE = "open-beauty-facts-odbl"
PARSER_VERSION = "1.0.0"
USER_AGENT = "ArayeshiCatalog/1.0 (catalog-import; contact: data-governance@localhost.invalid)"
LICENSE_REVIEWED_AT = datetime(2026, 8, 14, tzinfo=UTC)


class Command(BaseCommand):
    help = "Fetch, provenance-track and optionally publish qualified Open Beauty Facts records."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--pages", type=int, default=10)
        parser.add_argument("--page-size", type=int, default=100)
        parser.add_argument("--start-page", type=int, default=1)
        parser.add_argument("--max-products", type=int, default=1000)
        parser.add_argument("--minimum-completeness", default="0.15")
        parser.add_argument("--delay", type=float, default=6.1)
        parser.add_argument("--publish", action="store_true")
        parser.add_argument(
            "--input",
            type=Path,
            help="Read one API response from a local JSON fixture instead of the network.",
        )

    def handle(self, *args: Any, **options: Any) -> None:
        if options["pages"] < 1 or options["page_size"] not in range(1, 101):
            raise CommandError("pages must be positive and page-size must be between 1 and 100")
        if options["start_page"] < 1 or options["max_products"] < 1:
            raise CommandError("start-page and max-products must be positive")
        try:
            minimum = Decimal(options["minimum_completeness"])
        except InvalidOperation as error:
            raise CommandError("minimum-completeness must be a decimal") from error
        if not Decimal("0") <= minimum <= Decimal("1"):
            raise CommandError("minimum-completeness must be between 0 and 1")

        source = self._source()
        self._connector(source)
        author = self._user("web-catalog-author@system.invalid")
        reviewer = self._user("web-catalog-reviewer@system.invalid")
        publisher = self._user("web-catalog-publisher@system.invalid")
        categories = {item.code: item for item in Category.objects.filter(active=True)}
        if "beauty" not in categories:
            raise CommandError("Catalog taxonomy is missing; run seed_phase_two first")

        fetched = accepted = published = unchanged = 0
        for offset in range(options["pages"]):
            if accepted >= options["max_products"]:
                break
            page = options["start_page"] + offset
            payload, raw, request_url = self._payload(options, page)
            snapshot = self._snapshot(source, payload, raw, request_url, page)
            products = payload.get("products") or []
            if not isinstance(products, list):
                raise CommandError("API response products must be a list")
            fetched += len(products)
            page_accepted = 0
            for raw_record in products:
                if accepted >= options["max_products"]:
                    break
                if not isinstance(raw_record, dict):
                    continue
                record = normalized_record(raw_record, minimum_completeness=minimum)
                if record is None:
                    continue
                with transaction.atomic():
                    changed = self._upsert_record(
                        record=record,
                        source=source,
                        snapshot=snapshot,
                        categories=categories,
                        author=author,
                        reviewer=reviewer,
                        publisher=publisher,
                        should_publish=options["publish"],
                    )
                accepted += 1
                page_accepted += 1
                if changed:
                    published += int(options["publish"])
                else:
                    unchanged += 1
            self.stdout.write(
                f"page={page} fetched={len(products)} accepted={page_accepted} "
                f"running_total={accepted}"
            )
            if options["input"]:
                break
            if offset + 1 < options["pages"] and accepted < options["max_products"]:
                time.sleep(max(options["delay"], 0))

        self.stdout.write(
            self.style.SUCCESS(
                f"Open Beauty Facts sync complete: fetched={fetched}, qualified={accepted}, "
                f"published_or_updated={published}, unchanged={unchanged}, "
                f"mode={'publish' if options['publish'] else 'candidate-only'}."
            )
        )

    def _source(self) -> Source:
        source, _ = Source.objects.update_or_create(
            code=SOURCE_CODE,
            defaults={
                "name": "Open Beauty Facts",
                "kind": Source.Kind.OPEN_DATA,
                "publisher": "Open Food Facts Association and contributors",
                "base_url": f"{OPEN_BEAUTY_FACTS_BASE_URL}/",
                "terms_url": "https://world.openfoodfacts.org/terms-of-use",
                "license_code": "ODbL-1.0",
                "license_url": "https://opendatacommons.org/licenses/odbl/1-0/",
                "usage_scope": [
                    "barcode_discovery",
                    "brand_candidate",
                    "product_candidate",
                    "ingredient_candidate",
                    "public_catalog_open_data",
                ],
                "markets": ["GLOBAL"],
                "locales": ["mul"],
                "redistribution_allowed": True,
                "attribution_required": True,
                "automated_access_allowed": True,
                "status": Source.Status.ACTIVE,
                "legal_notes": (
                    "ODbL records remain source-labelled and attributable. Derived database "
                    "exports must preserve ODbL attribution/share-alike obligations. Product "
                    "images are separately attributed under CC BY-SA 3.0. Community data is "
                    "not official brand truth and must be checked against current packaging."
                ),
                "reviewed_at": LICENSE_REVIEWED_AT,
                "next_review_at": LICENSE_REVIEWED_AT + timedelta(days=180),
            },
        )
        return source

    def _connector(self, source: Source) -> None:
        ConnectorDefinition.objects.update_or_create(
            code="open-beauty-facts-api-v2",
            defaults={
                "source": source,
                "method": "api",
                "parser_name": "open_beauty_facts_v2",
                "parser_version": PARSER_VERSION,
                "mapping": {
                    "entity_type": "product",
                    "external_id": "code",
                    "name": "product_name",
                    "brand": "brands",
                    "ingredients": "ingredients_text",
                },
                "config_schema": {
                    "page_size_max": 100,
                    "rate_limit_seconds": 6,
                    "license": "ODbL-1.0",
                },
                "active": True,
            },
        )

    def _user(self, email: str) -> User:
        user, created = User.objects.get_or_create(
            email=email,
            defaults={"is_staff": True, "is_active": True, "status": User.Status.ACTIVE},
        )
        if created:
            user.set_unusable_password()
            user.save(update_fields=("password",))
        return user

    def _payload(self, options: dict[str, Any], page: int) -> tuple[dict[str, Any], bytes, str]:
        input_path = options["input"]
        if input_path:
            if not input_path.is_file():
                raise CommandError(f"Input fixture does not exist: {input_path}")
            raw = input_path.read_bytes()
            try:
                payload = json.loads(raw)
            except json.JSONDecodeError as error:
                raise CommandError(f"Input fixture is invalid JSON: {error}") from error
            return payload, raw, input_path.resolve().as_uri()
        request_url = open_beauty_facts_url(page=page, page_size=options["page_size"])
        payload, raw = fetch_open_json(request_url, user_agent=USER_AGENT)
        return payload, raw, request_url

    def _snapshot(
        self,
        source: Source,
        payload: dict[str, Any],
        raw: bytes,
        request_url: str,
        page: int,
    ) -> SourceSnapshot:
        snapshot, _ = SourceSnapshot.objects.get_or_create(
            source=source,
            checksum_sha256=hashlib.sha256(raw).hexdigest(),
            defaults={
                "external_id": f"api-v2-search-page-{page}",
                "request_url": request_url,
                "fetched_at": timezone.now(),
                "http_status": 200,
                "content_type": "application/json",
                "parser_name": "open_beauty_facts_v2",
                "parser_version": PARSER_VERSION,
                "payload": payload,
                "license_code_at_fetch": source.license_code,
                "status": SourceSnapshot.Status.PARSED,
            },
        )
        return snapshot

    def _upsert_record(
        self,
        *,
        record: dict[str, Any],
        source: Source,
        snapshot: SourceSnapshot,
        categories: dict[str, Category],
        author: User,
        reviewer: User,
        publisher: User,
        should_publish: bool,
    ) -> bool:
        external_id = record["external_id"]
        category = categories.get(record["category_code"], categories["beauty"])
        brand_external_id = hashlib.sha256(record["brand"].casefold().encode()).hexdigest()
        now = timezone.now()
        brand, _ = Brand.objects.update_or_create(
            source=source,
            source_external_id=brand_external_id,
            defaults={
                "canonical_name": record["brand"],
                "slug": stable_slug(
                    "obf-brand", record["brand"], brand_external_id, max_length=240
                ),
                "status": Brand.Status.CANDIDATE,
                "coverage_level": "D3",
                "source_checked_at": now,
                "next_review_at": now + timedelta(days=180),
                "owner": author,
                "is_demo": False,
            },
        )
        product_slug = stable_slug("obf", record["name"], external_id)
        product, _ = Product.objects.update_or_create(
            slug=product_slug,
            defaults={
                "brand": brand,
                "category": category,
                "canonical_name": record["name"],
                "lifecycle": Product.Lifecycle.ACTIVE,
                "coverage_level": "D3",
                "source_checked_at": now,
                "next_review_at": now + timedelta(days=180),
                "owner": author,
                "is_demo": False,
            },
        )
        code = external_id if external_id.isdigit() and len(external_id) in {8, 12, 13, 14} else ""
        sku, _ = SKU.objects.update_or_create(
            product=product,
            code=f"OBF-{external_id}",
            defaults={
                "name": record["quantity_label"] or record["name"],
                "gtin": code,
                "quantity_value": record["quantity_value"],
                "quantity_unit": record["quantity_unit"],
                "market": record["market"],
                "lifecycle": Product.Lifecycle.ACTIVE,
                "source": source,
            },
        )
        if record["market"]:
            ProductMarket.objects.update_or_create(
                product=product,
                country_code=record["market"],
                defaults={
                    "status": "observed_in_open_data",
                    "official_url": record["source_url"],
                    "source": source,
                    "first_seen_at": record["observed_at"],
                    "last_seen_at": now,
                },
            )
        if record["image_url"]:
            MediaAsset.objects.update_or_create(
                entity_type=CatalogRevision.EntityType.PRODUCT,
                entity_id=product.id,
                original_url=record["image_url"],
                defaults={
                    "kind": "packshot",
                    "source": source,
                    "checksum_sha256": hashlib.sha256(record["image_url"].encode()).hexdigest(),
                    "alt_fa": f"تصویر محصول {record['name']}",
                    "alt_en": f"Product image for {record['name']}",
                    "license_code": "CC-BY-SA-3.0",
                    "license_url": "https://creativecommons.org/licenses/by-sa/3.0/",
                    "attribution": "Open Beauty Facts contributors",
                    "territories": ["GLOBAL"],
                    "status": MediaAsset.Status.APPROVED,
                    "rights_verified_by": reviewer,
                    "rights_verified_at": now,
                },
            )

        candidate_payload = {
            "source_record": record["raw"],
            "normalized": {
                "name": record["name"],
                "brand": record["brand"],
                "category": category.code,
                "ingredient_text": record["ingredient_text"],
                "source_url": record["source_url"],
            },
        }
        EntityCandidate.objects.update_or_create(
            source=source,
            entity_type=CatalogRevision.EntityType.PRODUCT,
            external_id=f"product:{external_id}",
            defaults={
                "snapshot": snapshot,
                "proposed_data": candidate_payload,
                "normalized_name": record["name"].casefold(),
                "matched_entity_id": product.id,
                "match_score": Decimal("100"),
                "status": EntityCandidate.Status.ACCEPTED,
                "coverage_level": "D3",
                "market": record["market"],
                "freshness_due_at": now + timedelta(days=180),
                "owner": author,
            },
        )
        if not should_publish:
            return False

        brand_data = {
            "name": record["brand"],
            "description": {
                "fa": (
                    "برند ثبت‌شده در پایگاه داده باز Open Beauty Facts؛ مشخصات رسمی "
                    "برند جداگانه راستی‌آزمایی نشده است."
                ),
                "en": (
                    "Brand observed in Open Beauty Facts; official brand profile not "
                    "independently verified."
                ),
            },
        }
        product_data = {
            "name": record["name"],
            "description": {
                "fa": (
                    f"رکورد داده‌باز محصول «{record['name']}» از برند «{record['brand']}». "
                    "این اطلاعات مشارکتی است و باید با بسته‌بندی فعلی محصول تطبیق داده شود."
                ),
                "en": (
                    f"Open-data record for {record['name']} by {record['brand']}. "
                    "Community-maintained data must be checked against current packaging."
                ),
            },
            "usage": {
                "fa": (
                    "روش مصرف اختصاصی در منبع ثبت نشده است؛ دستور روی بسته‌بندی فعلی را دنبال کنید."
                ),
                "en": "No product-specific directions were recorded; follow the current packaging.",
            },
            "warnings": {
                "fa": (
                    "اطلاعات ممکن است ناقص یا قدیمی باشد. ترکیبات و هشدارها را روی "
                    "بسته‌بندی بررسی کنید؛ در صورت حساسیت مصرف را قطع کنید."
                ),
                "en": (
                    "Data may be incomplete or stale. Check ingredients and warnings "
                    "on-pack; stop use if irritation occurs."
                ),
            },
            "attributes": record["attributes"],
            "ingredient_text": record["ingredient_text"],
        }
        sku_data = {
            "name": sku.name,
            "code": sku.code,
            "gtin": sku.gtin,
            "quantity": record["quantity_label"] or "not_stated",
        }
        changed = False
        for entity, entity_type, data in (
            (brand, CatalogRevision.EntityType.BRAND, brand_data),
            (sku, CatalogRevision.EntityType.SKU, sku_data),
            (product, CatalogRevision.EntityType.PRODUCT, product_data),
        ):
            changed |= self._publish_if_changed(
                entity=entity,
                entity_type=entity_type,
                data=data,
                source=source,
                snapshot=snapshot,
                source_url=record["source_url"],
                market=record["market"],
                observed_at=record["observed_at"],
                author=author,
                reviewer=reviewer,
                publisher=publisher,
            )
        return changed

    def _publish_if_changed(
        self,
        *,
        entity: CatalogEntity,
        entity_type: str,
        data: dict[str, Any],
        source: Source,
        snapshot: SourceSnapshot,
        source_url: str,
        market: str,
        observed_at: Any,
        author: User,
        reviewer: User,
        publisher: User,
    ) -> bool:
        current = getattr(entity, "published_revision", None)
        if current and current.content_hash == content_hash(data):
            return False
        revision = create_revision(
            entity=entity,
            entity_type=entity_type,
            data=data,
            actor=author,
            change_summary="Open Beauty Facts synchronized source revision",
        )
        RevisionEvidence.objects.create(
            revision=revision,
            source=source,
            snapshot=snapshot,
            source_url=source_url,
            publisher=source.publisher,
            market=market,
            locale="mul",
            field_paths=list(data),
            excerpt="Structured open-data fields; consult the captured source snapshot.",
            observed_at=observed_at,
            license_confirmed=True,
        )
        submit_revision(revision=revision, actor=author)
        review_revision(
            revision=revision,
            reviewer=reviewer,
            approve=True,
            note="Automated open-data validation passed; source and license retained.",
        )
        publish_revision(revision=revision, publisher=publisher)
        return True
