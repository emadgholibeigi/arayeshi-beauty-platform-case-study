from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils.dateparse import parse_datetime

from catalog.models import EntityCandidate, Source, SourceSnapshot
from catalog.services import normalize_name


def phase_two_dir() -> Path:
    return settings.BASE_DIR.parents[1] / "data" / "phase-2"


class Command(BaseCommand):
    help = "Ingest generated Phase 2 discovery captures into immutable raw and D0 candidate zones."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--check", action="store_true")

    @transaction.atomic
    def handle(self, *args: Any, **options: Any) -> None:
        files = sorted(phase_two_dir().glob("discovery.*.generated.json"))
        if not files:
            raise CommandError("No generated discovery captures found")
        total = 0
        for path in files:
            raw = path.read_bytes()
            payload = json.loads(raw)
            source = Source.objects.filter(code=payload["source_code"]).first()
            if source is None:
                raise CommandError(f"Source is not seeded: {payload['source_code']}")
            expected_count = int(payload["count"])
            if options["check"]:
                actual = EntityCandidate.objects.filter(source=source).count()
                if actual < expected_count:
                    raise CommandError(
                        f"{source.code}: expected at least {expected_count} "
                        f"candidates, got {actual}"
                    )
                if not SourceSnapshot.objects.filter(
                    source=source, checksum_sha256=hashlib.sha256(raw).hexdigest()
                ).exists():
                    raise CommandError(f"Raw snapshot missing for {path.name}")
                total += expected_count
                continue
            fetched_at = parse_datetime(payload["fetched_at"])
            if fetched_at is None:
                raise CommandError(f"Invalid fetched_at in {path.name}")
            snapshot, _ = SourceSnapshot.objects.get_or_create(
                source=source,
                checksum_sha256=hashlib.sha256(raw).hexdigest(),
                defaults={
                    "external_id": path.name,
                    "request_url": payload["request_url"],
                    "fetched_at": fetched_at,
                    "http_status": 200,
                    "content_type": "application/json",
                    "parser_name": payload["parser"]["name"],
                    "parser_version": payload["parser"]["version"],
                    "payload": payload,
                    "license_code_at_fetch": payload["license"],
                    "status": SourceSnapshot.Status.PARSED,
                },
            )
            candidates = []
            for item in payload["candidates"]:
                name = str(item["name"]).strip()
                candidates.append(
                    EntityCandidate(
                        source=source,
                        snapshot=snapshot,
                        external_id=item["external_id"],
                        entity_type=item["entity_type"],
                        proposed_data=item,
                        normalized_name=normalize_name(name),
                        coverage_level="D0",
                        conflict_status=item.get("conflict_status", "unreviewed"),
                        status=EntityCandidate.Status.NEW,
                    )
                )
            EntityCandidate.objects.bulk_create(candidates, ignore_conflicts=True, batch_size=500)
            total += len(candidates)
            self.stdout.write(f"{source.code}: staged {len(candidates)} D0 candidates")
        message = (
            f"Phase 2 discovery check passed for {total} capture rows."
            if options["check"]
            else f"Phase 2 discovery ingested {total} capture rows; none were auto-published."
        )
        self.stdout.write(self.style.SUCCESS(message))
