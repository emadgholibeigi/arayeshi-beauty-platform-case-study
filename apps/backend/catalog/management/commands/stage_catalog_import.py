from __future__ import annotations

from pathlib import Path
from typing import Any

from django.core.management.base import BaseCommand, CommandError

from catalog.models import ConnectorDefinition
from catalog.services import apply_import, stage_import
from catalog.tabular import TabularImportError, read_tabular
from iam.models import User


class Command(BaseCommand):
    help = "Safely dry-run a CSV/JSON/XLSX catalog file and optionally create D0 candidates."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("path", type=Path)
        parser.add_argument("--connector", required=True)
        parser.add_argument("--actor-email", required=True)
        parser.add_argument("--apply", action="store_true")

    def handle(self, *args: Any, **options: Any) -> None:
        connector = ConnectorDefinition.objects.filter(
            code=options["connector"], active=True
        ).first()
        actor = User.objects.filter(email=options["actor_email"], is_active=True).first()
        if connector is None:
            raise CommandError("Active connector not found")
        if actor is None:
            raise CommandError("Active actor not found")
        try:
            rows = read_tabular(options["path"])
        except TabularImportError as error:
            raise CommandError(str(error)) from error
        if len(rows) > 5000:
            raise CommandError("A single batch may contain at most 5000 rows")
        batch = stage_import(
            connector=connector,
            rows=rows,
            actor=actor,
            filename=options["path"].name,
        )
        self.stdout.write(
            f"Dry-run {batch.id}: total={batch.total_rows}, valid={batch.valid_rows}, "
            f"errors={batch.error_rows}"
        )
        if options["apply"]:
            batch = apply_import(batch=batch, actor=actor)
            self.stdout.write(self.style.SUCCESS(f"Applied {batch.id}; candidates created."))
