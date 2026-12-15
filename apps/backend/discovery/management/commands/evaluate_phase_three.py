from __future__ import annotations

import io
import json
import statistics
import time
from pathlib import Path
from typing import Any

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand, CommandError
from PIL import Image

from catalog.models import CatalogProjection, CatalogRevision
from discovery.models import ContentEntry, GoldenQuery, SearchIndexRun, SynonymRule
from discovery.search import (
    autocomplete,
    barcode_lookup,
    search_products,
    visual_identify_candidate,
)
from discovery.services import DiscoveryWorkflowError, comparison_payload


class Command(BaseCommand):
    help = "Evaluate Phase 3 relevance, fallback latency, index parity and acceptance fixtures."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--output", type=Path)
        parser.add_argument("--check", action="store_true")
        parser.add_argument("--iterations", type=int, default=30)

    def handle(self, *args: Any, **options: Any) -> None:
        cases = []
        passed = 0
        golden = list(GoldenQuery.objects.filter(enabled=True))
        for item in golden:
            suggestions = autocomplete(item.query, item.locale, 20)
            actual = [
                f"{result['type']}:{result['url'].rstrip('/').split('/')[-1]}"
                for result in suggestions
            ]
            expected = [str(value) for value in item.expected]
            ranks = [actual.index(value) + 1 for value in expected if value in actual]
            ok = bool(ranks) and min(ranks) <= item.max_rank
            passed += int(ok)
            cases.append(
                {
                    "code": item.code,
                    "query": item.query,
                    "expected": expected,
                    "actual_top": actual[: item.max_rank],
                    "passed": ok,
                }
            )
        latencies = []
        search_backends: list[str] = []
        for _ in range(max(min(options["iterations"], 200), 5)):
            started = time.perf_counter()
            search_result = search_products(query="رژلب مات", limit=12)
            latencies.append((time.perf_counter() - started) * 1000)
            search_backends.append(search_result.backend)
        sorted_latencies = sorted(latencies)
        p95 = sorted_latencies[max(int(len(sorted_latencies) * 0.95) - 1, 0)]
        source_count = CatalogProjection.objects.filter(
            target="search", entity_type=CatalogRevision.EntityType.PRODUCT, status="ready"
        ).count()
        latest_index = SearchIndexRun.objects.filter(status="ready").first()
        index_parity = bool(latest_index and latest_index.document_count == source_count)
        barcode_ok = bool(barcode_lookup("DEMO-LVD-35"))
        visual_buffer = io.BytesIO()
        Image.new("RGB", (32, 32), "#742C4F").save(visual_buffer, format="PNG")
        visual_upload = ContentFile(visual_buffer.getvalue(), name="phase-three-visual.png")
        visual_result = visual_identify_candidate(visual_upload)
        visual_ok = bool(visual_result["matches"]) and not visual_result["persisted_input"]
        try:
            comparison = comparison_payload(["lumera-velvet-proof-demo", "lumera-satin-proof-demo"])
            compare_ok = len(comparison["products"]) == 2 and bool(comparison["rows"])
        except DiscoveryWorkflowError:
            compare_ok = False
        expected_search_backend = "opensearch" if settings.OPENSEARCH_URL else "database_fallback"
        backend_ready = bool(search_backends) and all(
            backend == expected_search_backend for backend in search_backends
        )
        report = {
            "definition": "Synthetic/expert acceptance data; not production user behavior.",
            "golden": {
                "passed": passed,
                "failed": len(cases) - passed,
                "total": len(cases),
                "score": round(passed / len(cases), 4) if cases else 0,
                "cases": cases,
            },
            "latency": {
                "backend": search_backends[0] if search_backends else "unknown",
                "expected_backend": expected_search_backend,
                "backend_ready": backend_ready,
                "iterations": len(latencies),
                "p50_ms": round(statistics.median(latencies), 2),
                "p95_ms": round(p95, 2),
                "budget_ms": 500,
            },
            "index": {
                "source_documents": source_count,
                "indexed_documents": latest_index.document_count if latest_index else 0,
                "parity": index_parity,
                "backend": latest_index.backend if latest_index else None,
                "checksum": latest_index.checksum_sha256 if latest_index else "",
            },
            "fixtures": {
                "barcode": barcode_ok,
                "visual": visual_ok,
                "compare": compare_ok,
            },
            "assets": {
                "active_synonyms": SynonymRule.objects.filter(status="active").count(),
                "published_content": ContentEntry.objects.filter(status="published").count(),
            },
        }
        if options["output"]:
            output = options["output"]
            if not output.is_absolute():
                output = Path.cwd() / output
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(
                json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
            self.stdout.write(f"Phase 3 relevance report written to {output}")
        failures = []
        if passed != len(cases) or not cases:
            failures.append("golden relevance")
        if p95 > 500:
            failures.append("search p95")
        if not backend_ready:
            failures.append("search backend readiness")
        if not index_parity:
            failures.append("index parity")
        if not barcode_ok:
            failures.append("barcode fixture")
        if not visual_ok:
            failures.append("visual fixture")
        if not compare_ok:
            failures.append("comparison fixture")
        if options["check"] and failures:
            raise CommandError(f"Phase 3 acceptance failed: {', '.join(failures)}")
        self.stdout.write(
            self.style.SUCCESS(
                f"Phase 3 evaluation: golden={passed}/{len(cases)}, p95={p95:.2f}ms, "
                f"index_parity={index_parity}, barcode={barcode_ok}, visual={visual_ok}, "
                f"compare={compare_ok}."
            )
        )
