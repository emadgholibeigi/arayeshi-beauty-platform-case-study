from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from django.core.management.base import BaseCommand
from django.db.models import Count
from django.utils import timezone

from catalog.models import (
    SKU,
    Brand,
    CatalogProjection,
    Category,
    ConnectorDefinition,
    EntityCandidate,
    Ingredient,
    Product,
    Source,
    SourceSnapshot,
)


class Command(BaseCommand):
    help = "Emit an honest Phase 2 coverage snapshot by source and D0-D5 maturity."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--output", type=Path)

    def handle(self, *args: Any, **options: Any) -> None:
        by_source = list(
            EntityCandidate.objects.values("source__code", "source__license_code")
            .annotate(rows=Count("id"), unique_names=Count("normalized_name", distinct=True))
            .order_by("source__code")
        )
        report = {
            "generated_at": timezone.now().isoformat(),
            "definition": (
                "Coverage is measured over observed source candidates, not an unknowable fixed "
                "denominator of every brand in the world."
            ),
            "candidate_zone": {
                "rows": EntityCandidate.objects.count(),
                "unique_normalized_names": EntityCandidate.objects.values("normalized_name")
                .distinct()
                .count(),
                "by_source": by_source,
                "auto_published": 0,
            },
            "master_by_coverage": {
                item["coverage_level"]: item["count"]
                for item in Brand.objects.values("coverage_level").annotate(count=Count("id"))
            },
            "published": {
                "brands": Brand.objects.filter(published_revision__isnull=False).count(),
                "products": Product.objects.filter(published_revision__isnull=False).count(),
                "skus": SKU.objects.filter(published_revision__isnull=False).count(),
                "demo_products": Product.objects.filter(
                    published_revision__isnull=False, is_demo=True
                ).count(),
                "real_products": Product.objects.filter(
                    published_revision__isnull=False, is_demo=False
                ).count(),
                "search_staging_documents": CatalogProjection.objects.filter(
                    target=CatalogProjection.Target.SEARCH, status="ready"
                ).count(),
                "rag_staging_documents": CatalogProjection.objects.filter(
                    target=CatalogProjection.Target.RAG, status="ready"
                ).count(),
            },
            "governance_assets": {
                "sources": Source.objects.count(),
                "sources_active": Source.objects.filter(status=Source.Status.ACTIVE).count(),
                "sources_legal_review": Source.objects.filter(status=Source.Status.REVIEW).count(),
                "raw_snapshots": SourceSnapshot.objects.count(),
                "taxonomy_nodes": Category.objects.count(),
                "ingredient_candidates": Ingredient.objects.count(),
                "connectors": ConnectorDefinition.objects.filter(active=True).count(),
            },
        }
        serialized = json.dumps(report, ensure_ascii=False, indent=2, default=str) + "\n"
        if options["output"]:
            output: Path = options["output"]
            output.write_text(serialized, encoding="utf-8")
            self.stdout.write(self.style.SUCCESS(f"Coverage snapshot written to {output}"))
        else:
            self.stdout.write(serialized)
