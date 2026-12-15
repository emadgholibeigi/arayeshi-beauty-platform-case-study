from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

from django.core.management import call_command
from django.test import TestCase

from catalog.models import (
    SKU,
    Brand,
    CatalogRevision,
    EntityCandidate,
    Product,
    Source,
    SourceSnapshot,
)
from catalog.web_data import category_code, normalized_record, quantity


class OpenBeautyFactsNormalizationTests(TestCase):
    def test_normalizes_traceable_cosmetic_record(self) -> None:
        record = {
            "code": "1234567890123",
            "product_name_en": "Velvet Lip Color",
            "brands": "Example Beauty, Parent Group",
            "categories_tags": ["en:lipsticks"],
            "quantity": "3.5 ml",
            "ingredients_text_en": "Aqua, Glycerin",
            "countries_tags": ["en:france"],
            "completeness": 0.75,
            "last_modified_t": 1_700_000_000,
        }

        result = normalized_record(record, minimum_completeness=Decimal("0.15"))

        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result["brand"], "Example Beauty")
        self.assertEqual(result["category_code"], "lipstick")
        self.assertEqual(result["market"], "FR")
        self.assertEqual(result["ingredient_text"], "Aqua, Glycerin")
        self.assertEqual(result["attributes"]["data_license"], "ODbL-1.0")

    def test_rejects_incomplete_identity_and_parses_quantity(self) -> None:
        self.assertIsNone(
            normalized_record(
                {"code": "1", "product_name": "No brand", "completeness": 1},
                minimum_completeness=Decimal("0.1"),
            )
        )
        amount, unit, label = quantity({"quantity": "50 ml"})
        self.assertEqual((amount, unit, label), (Decimal("50.000"), "ml", "50 ml"))
        self.assertEqual(category_code({"categories_tags": ["en:mascaras"]}), "mascara")


class OpenBeautyFactsSyncCommandTests(TestCase):
    def setUp(self) -> None:
        call_command("seed_phase_two", verbosity=0)

    def test_publish_is_provenance_complete_and_idempotent(self) -> None:
        payload = {
            "count": 1,
            "products": [
                {
                    "code": "9876543210123",
                    "product_name_en": "Source Verified Mascara",
                    "brands": "Traceable Beauty",
                    "categories_tags": ["en:mascaras"],
                    "quantity": "9 ml",
                    "product_quantity": 9,
                    "product_quantity_unit": "ml",
                    "ingredients_text_en": "Aqua, Glycerin",
                    "countries_tags": ["en:france"],
                    "lang": "en",
                    "last_modified_t": 1_700_000_000,
                    "completeness": 0.8,
                }
            ],
        }
        with TemporaryDirectory() as directory:
            fixture = Path(directory) / "obf.json"
            fixture.write_text(json.dumps(payload), encoding="utf-8")
            for _ in range(2):
                call_command(
                    "sync_open_beauty_facts",
                    input=fixture,
                    pages=1,
                    page_size=1,
                    max_products=1,
                    minimum_completeness="0.15",
                    delay=0,
                    publish=True,
                    verbosity=0,
                )

        source = Source.objects.get(code="open-beauty-facts-odbl")
        product = Product.objects.get(canonical_name="Source Verified Mascara")
        self.assertTrue(source.redistribution_allowed)
        self.assertEqual(source.license_code, "ODbL-1.0")
        self.assertIsNotNone(product.published_revision)
        self.assertEqual(product.published_revision.data["ingredient_text"], "Aqua, Glycerin")
        self.assertEqual(Brand.objects.filter(source=source).count(), 1)
        self.assertEqual(SKU.objects.filter(product=product).count(), 1)
        self.assertEqual(SourceSnapshot.objects.filter(source=source).count(), 1)
        self.assertEqual(EntityCandidate.objects.filter(source=source).count(), 1)
        self.assertEqual(
            CatalogRevision.objects.filter(
                entity_type=CatalogRevision.EntityType.PRODUCT,
                entity_id=product.id,
            ).count(),
            1,
        )
