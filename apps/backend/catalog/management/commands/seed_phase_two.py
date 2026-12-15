from __future__ import annotations

import hashlib
import json
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
from typing import Any

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from catalog.models import (
    SKU,
    AttributeDefinition,
    Brand,
    CatalogProjection,
    Category,
    Claim,
    ConnectorDefinition,
    Formula,
    FormulaIngredient,
    Ingredient,
    MediaAsset,
    Product,
    ProductMarket,
    RevisionEvidence,
    Source,
    SourceSnapshot,
)
from catalog.services import (
    CatalogEntity,
    create_revision,
    publish_revision,
    rebuild_category_closure,
    review_revision,
    submit_revision,
)
from iam.models import User


def phase_two_dir() -> Path:
    return settings.BASE_DIR.parents[1] / "data" / "phase-2"


def load_json(name: str) -> Any:
    path = phase_two_dir() / name
    if not path.is_file():
        raise CommandError(f"Required Phase 2 data file is missing: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def parsed_datetime(value: str | None) -> Any:
    if value is None:
        return None
    result = parse_datetime(value)
    if result is None:
        raise CommandError(f"Invalid ISO datetime: {value}")
    return result


class Command(BaseCommand):
    help = "Idempotently seed Phase 2 source governance, taxonomy, attributes and connectors."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument(
            "--with-demo", action="store_true", help="Publish fictional local demo data"
        )
        parser.add_argument("--check", action="store_true", help="Validate without writing")

    @transaction.atomic
    def handle(self, *args: Any, **options: Any) -> None:
        if options["with_demo"] and not settings.ALLOW_SYNTHETIC_CATALOG_DEMO:
            raise CommandError("Synthetic Phase 2 demo data is disabled in this environment")
        sources = load_json("source_registry.json")
        taxonomy = load_json("taxonomy.json")
        attributes = load_json("attribute_templates.json")
        ingredients = load_json("ingredients_seed.json")
        connectors = load_json("connectors.json")
        if options["check"]:
            self._check(
                sources, taxonomy, attributes, ingredients, connectors, options["with_demo"]
            )
            self.stdout.write(self.style.SUCCESS("Phase 2 seed state is complete."))
            return

        source_objects: dict[str, Source] = {}
        for item in sources:
            defaults = dict(item)
            code = defaults.pop("code")
            defaults["reviewed_at"] = parsed_datetime(defaults["reviewed_at"])
            defaults["next_review_at"] = parsed_datetime(defaults["next_review_at"])
            source, _ = Source.objects.update_or_create(code=code, defaults=defaults)
            source_objects[code] = source

        category_objects: dict[str, Category] = {}
        pending = list(taxonomy)
        while pending:
            progressed = False
            for item in list(pending):
                parent_code = item["parent"]
                if parent_code and parent_code not in category_objects:
                    continue
                category, _ = Category.objects.update_or_create(
                    code=item["code"],
                    defaults={
                        "slug": item["slug"],
                        "name_fa": item["name_fa"],
                        "name_en": item["name_en"],
                        "description_fa": item.get("description_fa", ""),
                        "parent": category_objects.get(parent_code),
                        "path": "pending",
                        "position": item["position"],
                        "active": True,
                        "source": source_objects["phase2-synthetic-demo"],
                    },
                )
                category_objects[item["code"]] = category
                pending.remove(item)
                progressed = True
            if not progressed:
                raise CommandError("Taxonomy has an unresolved parent or cycle")
        rebuild_category_closure()

        for item in attributes:
            AttributeDefinition.objects.update_or_create(
                category=category_objects[item["category"]],
                code=item["code"],
                defaults={
                    "label_fa": item["label_fa"],
                    "label_en": item["label_en"],
                    "data_type": item["data_type"],
                    "unit_code": item.get("unit", ""),
                    "required_for_publish": item["required"],
                    "sensitive": item.get("sensitive", False),
                    "filterable": True,
                    "searchable": item["data_type"] == "text",
                    "enum_options": item["options"],
                    "validation_rules": item.get("validation", {}),
                },
            )

        for item in ingredients:
            Ingredient.objects.update_or_create(
                inci_name=item["inci"],
                defaults={
                    "common_name_fa": item["name_fa"],
                    "functions": item["functions"],
                    "source": source_objects["eu-cosing"],
                    "source_url": source_objects["eu-cosing"].base_url,
                    "source_checked_at": timezone.now(),
                    "regulatory_note": (
                        "CosIng identity/function context is informative, non-binding, and "
                        "does not "
                        "prove that this ingredient is approved or safe in a specific product."
                    ),
                },
            )

        for item in connectors:
            ConnectorDefinition.objects.update_or_create(
                code=item["code"],
                defaults={
                    "source": source_objects[item["source"]],
                    "method": item["method"],
                    "parser_name": item["parser_name"],
                    "parser_version": item["parser_version"],
                    "mapping": item["mapping"],
                    "config_schema": {
                        "required": ["external_id", "entity_type", "name"],
                        "max_rows": 5000,
                    },
                    "active": True,
                },
            )

        if options["with_demo"]:
            self._seed_demo(source_objects, category_objects)
        self.stdout.write(
            self.style.SUCCESS(
                f"Phase 2 seeded: {len(sources)} sources, {len(taxonomy)} categories, "
                f"{len(attributes)} attribute rules, {len(ingredients)} ingredient candidates, "
                f"{len(connectors)} connectors."
            )
        )

    def _user(self, email: str) -> User:
        user, _ = User.objects.get_or_create(
            email=email,
            defaults={"is_staff": True, "is_active": True, "status": User.Status.ACTIVE},
        )
        user.set_unusable_password()
        user.save(update_fields=("password",))
        return user

    def _seed_demo(self, sources: dict[str, Source], categories: dict[str, Category]) -> None:
        author = self._user("phase2-author@example.invalid")
        reviewer = self._user("phase2-reviewer@example.invalid")
        publisher = self._user("phase2-publisher@example.invalid")
        source = sources["phase2-synthetic-demo"]
        payload = {
            "fixture": "phase2-demo-v1",
            "notice": "Fictional acceptance data; not a real cosmetic product.",
        }
        snapshot, _ = SourceSnapshot.objects.get_or_create(
            source=source,
            checksum_sha256=hashlib.sha256(
                json.dumps(payload, sort_keys=True).encode()
            ).hexdigest(),
            defaults={
                "external_id": "phase2-demo-v1",
                "request_url": "https://example.invalid/phase-2-demo/source.json",
                "fetched_at": timezone.now(),
                "parser_name": "synthetic_fixture",
                "parser_version": "1.0.0",
                "payload": payload,
                "license_code_at_fetch": source.license_code,
                "status": SourceSnapshot.Status.PARSED,
            },
        )
        brand, _ = Brand.objects.update_or_create(
            slug="lumera-lab-demo",
            defaults={
                "canonical_name": "Lumera Lab Demo",
                "name_fa": "لومرا لب (نمایشی)",
                "country_code": "ZZ",
                "official_website": "https://example.invalid/lumera",
                "status": Brand.Status.CANDIDATE,
                "coverage_level": "D3",
                "source": source,
                "source_external_id": "demo-brand-lumera",
                "source_checked_at": timezone.now(),
                "next_review_at": timezone.now() + timedelta(days=365),
                "owner": author,
                "is_demo": True,
            },
        )
        product, _ = Product.objects.update_or_create(
            slug="lumera-velvet-proof-demo",
            defaults={
                "brand": brand,
                "category": categories["lipstick"],
                "canonical_name": "Velvet Proof Lipstick Demo",
                "lifecycle": Product.Lifecycle.ACTIVE,
                "coverage_level": "D3",
                "source_checked_at": timezone.now(),
                "next_review_at": timezone.now() + timedelta(days=180),
                "owner": author,
                "is_demo": True,
            },
        )
        sku, _ = SKU.objects.update_or_create(
            product=product,
            code="LVD-ROSE-35",
            defaults={
                "name": "رز ۳۵ (نمایشی)",
                "gtin": "",
                "mpn": "DEMO-LVD-35",
                "shade_code": "35",
                "shade_name": "Rose Evidence",
                "quantity_value": Decimal("3.500"),
                "quantity_unit": "g",
                "market": "ZZ",
                "source": source,
            },
        )
        ProductMarket.objects.update_or_create(
            product=product,
            country_code="ZZ",
            defaults={
                "status": "demo_only",
                "official_url": "https://example.invalid/lumera/velvet-proof",
                "responsible_party": "Fictional Phase 2 fixture",
                "source": source,
                "first_seen_at": timezone.now(),
                "last_seen_at": timezone.now(),
            },
        )
        media, _ = MediaAsset.objects.update_or_create(
            entity_type="product",
            entity_id=product.id,
            checksum_sha256="a" * 64,
            defaults={
                "kind": "packshot",
                "source": source,
                "original_url": "https://placehold.co/900x1100/742C4F/FFF7F9?text=Lumera+Demo",
                "alt_fa": "تصویر نمایشی رژ لب خیالی لومرا",
                "alt_en": "Synthetic Lumera lipstick packshot",
                "aspect_ratio": "9:11",
                "dominant_color": "#742C4F",
                "license_code": "CC0-1.0",
                "license_url": source.license_url,
                "attribution": "Synthetic Phase 2 acceptance fixture",
                "status": MediaAsset.Status.APPROVED,
                "rights_verified_by": reviewer,
                "rights_verified_at": timezone.now(),
            },
        )
        del media
        glycerin = Ingredient.objects.get(inci_name="GLYCERIN")
        water = Ingredient.objects.get(inci_name="AQUA")
        color = Ingredient.objects.get(inci_name="CI 15850")
        formula, _ = Formula.objects.update_or_create(
            product=product,
            sku=sku,
            market="ZZ",
            version_label="demo-2026",
            defaults={
                "effective_from": date(2026, 8, 1),
                "status": "current",
                "packaging_check_required": True,
                "source": source,
                "source_url": "https://example.invalid/lumera/velvet-proof/formula",
            },
        )
        for position, ingredient in enumerate((water, glycerin, color), start=1):
            FormulaIngredient.objects.update_or_create(
                formula=formula,
                position=position,
                defaults={"ingredient": ingredient},
            )
        Claim.objects.update_or_create(
            product=product,
            sku=None,
            kind=Claim.Kind.OFFICIAL,
            locale="fa-IR",
            text="فینیش مخملی نمایشی؛ این ادعا صرفاً fixture آزمون است.",
            defaults={
                "market": "ZZ",
                "source": source,
                "source_url": "https://example.invalid/lumera/velvet-proof/claims",
                "observed_at": timezone.now(),
                "status": "verified",
            },
        )
        entity_specs: list[tuple[CatalogEntity, str, dict[str, Any]]] = [
            (
                brand,
                "brand",
                {
                    "name": "لومرا لب (داده نمایشی)",
                    "description": {
                        "fa": "برند کاملاً خیالی برای اثبات گردش منبع تا انتشار فاز ۲.",
                        "en": "A fictional brand used only for the Phase 2 acceptance flow.",
                    },
                },
            ),
            (
                sku,
                "sku",
                {"name": "رز ۳۵ (نمایشی)", "code": "LVD-ROSE-35"},
            ),
            (
                product,
                "product",
                {
                    "name": "رژ لب Velvet Proof (نمایشی)",
                    "description": {
                        "fa": "محصول خیالی منبع‌دار برای آزمون تجربه کاتالوگ؛ قابل فروش نیست.",
                        "en": "Fictional sourced catalog fixture; not for sale.",
                    },
                    "usage": {"fa": "صرفاً داده نمایشی؛ استفاده واقعی ندارد."},
                    "warnings": {"fa": "محصول واقعی نیست. ترکیبات بسته‌بندی واقعی را بررسی کنید."},
                    "attributes": {
                        "target_audience": ["adult"],
                        "country_of_origin": "ZZ",
                        "form": "solid",
                        "net_quantity": {"value": 3.5, "unit": "g"},
                        "finish": "matte",
                        "coverage": "buildable",
                        "color_family": "pink",
                    },
                },
            ),
        ]
        for entity, entity_type, data in entity_specs:
            if getattr(entity, "published_revision_id", None):
                continue
            revision = create_revision(
                entity=entity,
                entity_type=entity_type,
                data=data,
                actor=author,
                change_summary="Phase 2 synthetic end-to-end acceptance fixture",
            )
            RevisionEvidence.objects.create(
                revision=revision,
                source=source,
                snapshot=snapshot,
                source_url=snapshot.request_url,
                publisher=source.publisher,
                market="ZZ",
                locale="fa-IR",
                field_paths=list(data.keys()),
                excerpt="Fictional CC0 fixture generated by the project.",
                observed_at=timezone.now(),
                license_confirmed=True,
            )
            submit_revision(revision=revision, actor=author)
            review_revision(
                revision=revision, reviewer=reviewer, approve=True, note="Fixture verified"
            )
            publish_revision(revision=revision, publisher=publisher)

    def _check(
        self,
        sources: list[dict[str, Any]],
        taxonomy: list[dict[str, Any]],
        attributes: list[dict[str, Any]],
        ingredients: list[dict[str, Any]],
        connectors: list[dict[str, Any]],
        with_demo: bool,
    ) -> None:
        checks = (
            (Source, "code", [item["code"] for item in sources]),
            (Category, "code", [item["code"] for item in taxonomy]),
            (Ingredient, "inci_name", [item["inci"] for item in ingredients]),
            (ConnectorDefinition, "code", [item["code"] for item in connectors]),
        )
        for model, field, expected in checks:
            actual = set(
                model.objects.filter(**{f"{field}__in": expected}).values_list(field, flat=True)
            )
            missing = sorted(set(expected) - actual)
            if missing:
                raise CommandError(f"Missing {model.__name__}: {', '.join(missing[:10])}")
        for item in attributes:
            if not AttributeDefinition.objects.filter(
                category__code=item["category"], code=item["code"]
            ).exists():
                raise CommandError(f"Missing attribute: {item['category']}:{item['code']}")
        if with_demo:
            product = Product.objects.filter(slug="lumera-velvet-proof-demo").first()
            if not product or not product.published_revision_id:
                raise CommandError("Phase 2 demo product is not published")
            expected_targets = set(CatalogProjection.Target.values)
            actual_targets = set(
                CatalogProjection.objects.filter(entity_id=product.id).values_list(
                    "target", flat=True
                )
            )
            if expected_targets != actual_targets:
                raise CommandError("Phase 2 demo projections are incomplete")
