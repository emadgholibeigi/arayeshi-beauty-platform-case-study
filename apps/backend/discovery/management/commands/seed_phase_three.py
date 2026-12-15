from __future__ import annotations

import copy
import json
from datetime import timedelta
from pathlib import Path
from typing import Any

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from catalog.models import (
    SKU,
    CatalogName,
    CatalogProjection,
    Product,
    ProductAttributeValue,
    RevisionEvidence,
    Source,
)
from catalog.services import (
    content_hash,
    create_revision,
    projection_document,
    publish_revision,
    review_revision,
    submit_revision,
)
from discovery.models import ContentEntry, GoldenQuery, QuerySuggestion, SynonymRule
from discovery.normalization import normalize_query
from discovery.services import (
    create_content_revision,
    publish_content,
    review_content,
    submit_content,
)
from iam.models import User


def data_dir() -> Path:
    return settings.BASE_DIR.parents[1] / "data" / "phase-3"


def load_json(name: str) -> Any:
    path = data_dir() / name
    if not path.is_file():
        raise CommandError(f"Required Phase 3 data file is missing: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


class Command(BaseCommand):
    help = "Seed the governed Phase 3 discovery, relevance and editorial reference data."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--check", action="store_true")
        parser.add_argument("--with-demo", action="store_true")

    @transaction.atomic
    def handle(self, *args: Any, **options: Any) -> None:
        synonyms = load_json("synonyms.json")
        suggestions = load_json("query_suggestions.json")
        golden = load_json("golden_queries.json")
        content = load_json("content_seed.json")
        if options["check"]:
            self._check(synonyms, suggestions, golden, content, options["with_demo"])
            self.stdout.write(self.style.SUCCESS("Phase 3 seed state is complete."))
            return

        author = self._user("phase3-author@example.invalid")
        reviewer = self._user("phase3-reviewer@example.invalid")
        publisher = self._user("phase3-publisher@example.invalid")
        for item in synonyms:
            canonical = normalize_query(item["canonical"])
            terms = [normalize_query(value) for value in item["terms"]]
            SynonymRule.objects.update_or_create(
                locale="fa-IR",
                normalized_canonical=canonical,
                kind=item["kind"],
                defaults={
                    "canonical": item["canonical"],
                    "terms": item["terms"],
                    "normalized_terms": terms,
                    "status": SynonymRule.Status.ACTIVE,
                    "source_label": "Phase 3 expert-curated acceptance registry",
                    "source_url": "",
                    "owner": author,
                    "reviewed_by": reviewer,
                    "reviewed_at": timezone.now(),
                },
            )
        for item in suggestions:
            QuerySuggestion.objects.update_or_create(
                locale="fa-IR",
                normalized_text=normalize_query(item["text"]),
                kind=QuerySuggestion.Kind.QUERY,
                defaults={
                    "text": item["text"],
                    "destination": item["destination"],
                    "weight": item["weight"],
                    "active": True,
                    "sponsored": False,
                    "source_label": "Phase 3 editorial suggestion registry",
                },
            )
        for item in golden:
            GoldenQuery.objects.update_or_create(
                code=item["code"],
                defaults={
                    "locale": "fa-IR",
                    "query": item["query"],
                    "expected": item["expected"],
                    "max_rank": 5,
                    "family": item["family"],
                    "source_label": "Phase 3 expert acceptance set; not user behavior",
                    "enabled": True,
                },
            )
        for item in content:
            entry, _ = ContentEntry.objects.update_or_create(
                slug=item["slug"],
                locale="fa-IR",
                defaults={
                    "kind": item["kind"],
                    "audience": "public",
                    "owner": author,
                    "next_review_at": timezone.now() + timedelta(days=180),
                },
            )
            if entry.published_revision and entry.published_revision.title == item["title"]:
                continue
            revision = create_content_revision(
                entry=entry,
                actor=author,
                data={
                    **item,
                    "canonical_path": f"/magazine/{item['slug']}",
                    "related_entities": [],
                    "knowledge_eligible": True,
                },
                change_summary="Phase 3 governed editorial seed",
            )
            submit_content(revision, author)
            review_content(revision, reviewer, True, "Source, tone and SEO reviewed")
            publish_content(revision, publisher)
        if options["with_demo"]:
            self._seed_comparison_demo(author, reviewer, publisher)
        self.stdout.write(
            self.style.SUCCESS(
                f"Phase 3 seeded: {len(synonyms)} synonym rules, {len(suggestions)} suggestions, "
                f"{len(golden)} golden queries and {len(content)} published content entries."
            )
        )

    def _user(self, email: str) -> User:
        user, _ = User.objects.get_or_create(
            email=email,
            defaults={"is_active": True, "status": User.Status.ACTIVE, "is_staff": True},
        )
        return user

    def _seed_comparison_demo(self, author: User, reviewer: User, publisher: User) -> None:
        base = (
            Product.objects.select_related("brand", "category", "published_revision")
            .filter(slug="lumera-velvet-proof-demo", is_demo=True, published_revision__isnull=False)
            .first()
        )
        if not base or not base.published_revision:
            raise CommandError("Phase 2 demo must be seeded before the Phase 3 comparison fixture")
        source = Source.objects.get(code="phase2-synthetic-demo")
        product, _ = Product.objects.update_or_create(
            slug="lumera-satin-proof-demo",
            defaults={
                "brand": base.brand,
                "category": base.category,
                "canonical_name": "Satin Proof Lipstick Demo",
                "lifecycle": Product.Lifecycle.ACTIVE,
                "coverage_level": "D3",
                "source_checked_at": timezone.now(),
                "next_review_at": timezone.now() + timedelta(days=180),
                "owner": author,
                "is_demo": True,
            },
        )
        SKU.objects.update_or_create(
            product=product,
            code="LSD-PLUM-21",
            defaults={
                "name": "آلوئی ۲۱ (نمایشی)",
                "gtin": "",
                "mpn": "DEMO-LSD-21",
                "shade_code": "21",
                "shade_name": "Plum Evidence",
                "quantity_value": 3.5,
                "quantity_unit": "g",
                "market": "ZZ",
                "source": source,
            },
        )
        for value in ProductAttributeValue.objects.filter(product=base, sku__isnull=True):
            copied = copy.deepcopy(value.value)
            if value.definition.code == "finish":
                copied = "satin"
            if value.definition.code == "color_family":
                copied = "plum"
            ProductAttributeValue.objects.update_or_create(
                product=product,
                sku=None,
                definition=value.definition,
                defaults={"value": copied, "source": source},
            )
        from catalog.models import MediaAsset

        MediaAsset.objects.update_or_create(
            entity_type="product",
            entity_id=product.id,
            checksum_sha256="b" * 64,
            defaults={
                "kind": "packshot",
                "source": source,
                "original_url": "https://placehold.co/900x1100/4B244A/FFF7F9?text=Satin+Demo",
                "alt_fa": "تصویر نمایشی رژ لب ساتن خیالی لومرا",
                "alt_en": "Synthetic Lumera satin lipstick fixture",
                "aspect_ratio": "9:11",
                "dominant_color": "#4B244A",
                "position": 0,
                "license_code": "SYNTHETIC-INTERNAL",
                "license_url": "https://example.invalid/phase-3-fixture-license",
                "attribution": "Synthetic Phase 3 comparison fixture",
                "territories": ["ZZ"],
                "status": MediaAsset.Status.APPROVED,
                "rights_verified_by": reviewer,
                "rights_verified_at": timezone.now(),
            },
        )
        CatalogName.objects.update_or_create(
            entity_type="product",
            entity_id=product.id,
            locale="fa-IR",
            kind=CatalogName.Kind.ALIAS,
            normalized_value=normalize_query("رژ لب ساتن لومرا"),
            defaults={
                "value": "رژ لب ساتن لومرا",
                "machine_generated": False,
                "status": "published",
                "reviewed_by": reviewer,
                "reviewed_at": timezone.now(),
            },
        )
        if product.published_revision_id:
            revision = product.published_revision
            if revision is None:
                raise CommandError("Published Phase 3 product revision is missing")
            document = projection_document(product, revision)
            digest = content_hash(document)
            for target in CatalogProjection.Target.values:
                CatalogProjection.objects.update_or_create(
                    entity_type="product",
                    entity_id=product.id,
                    target=target,
                    defaults={
                        "revision": revision,
                        "document": document,
                        "document_hash": digest,
                    },
                )
            return
        data = copy.deepcopy(base.published_revision.data)
        data["name"] = {
            "fa": "رژ لب Satin Proof (نمایشی)",
            "en": "Satin Proof Lipstick Demo",
        }
        data["description"] = {
            "fa": "fixture خیالی دوم برای آزمون مقایسه و جست‌وجو؛ قابل فروش نیست.",
            "en": "Second fictional comparison fixture; not for sale.",
        }
        data["attributes"]["finish"] = "satin"
        data["attributes"]["color_family"] = "plum"
        revision = create_revision(
            entity=product,
            entity_type="product",
            data=data,
            actor=author,
            change_summary="Phase 3 synthetic comparison fixture",
        )
        evidence = base.published_revision.evidence.select_related("source", "snapshot").first()
        if not evidence:
            raise CommandError("Phase 2 demo evidence is missing")
        RevisionEvidence.objects.create(
            revision=revision,
            source=evidence.source,
            snapshot=evidence.snapshot,
            source_url=evidence.source_url,
            publisher=evidence.publisher,
            market=evidence.market,
            locale=evidence.locale,
            field_paths=["$"],
            excerpt="Synthetic comparison acceptance data",
            observed_at=timezone.now(),
            license_confirmed=True,
            conflict_status="clear",
        )
        submit_revision(revision=revision, actor=author)
        review_revision(
            revision=revision,
            reviewer=reviewer,
            approve=True,
            note="Synthetic source and category rules reviewed",
        )
        publish_revision(revision=revision, publisher=publisher)

    def _check(
        self,
        synonyms: list[dict[str, Any]],
        suggestions: list[dict[str, Any]],
        golden: list[dict[str, Any]],
        content: list[dict[str, Any]],
        with_demo: bool,
    ) -> None:
        missing_synonyms = [
            item["canonical"]
            for item in synonyms
            if not SynonymRule.objects.filter(
                normalized_canonical=normalize_query(item["canonical"]),
                kind=item["kind"],
                status=SynonymRule.Status.ACTIVE,
            ).exists()
        ]
        missing_suggestions = [
            item["text"]
            for item in suggestions
            if not QuerySuggestion.objects.filter(
                normalized_text=normalize_query(item["text"]), active=True
            ).exists()
        ]
        missing_golden = [
            item["code"]
            for item in golden
            if not GoldenQuery.objects.filter(code=item["code"], enabled=True).exists()
        ]
        missing_content = [
            item["slug"]
            for item in content
            if not ContentEntry.objects.filter(
                slug=item["slug"], status="published", published_revision__isnull=False
            ).exists()
        ]
        demo_missing = (
            with_demo
            and not Product.objects.filter(
                slug="lumera-satin-proof-demo",
                is_demo=True,
                coverage_level__gte="D3",
                published_revision__isnull=False,
            ).exists()
        )
        if (
            missing_synonyms
            or missing_suggestions
            or missing_golden
            or missing_content
            or demo_missing
        ):
            raise CommandError(
                "Phase 3 seed is incomplete: "
                f"synonyms={missing_synonyms}, suggestions={missing_suggestions}, "
                f"golden={missing_golden}, content={missing_content}, demo_missing={demo_missing}"
            )
