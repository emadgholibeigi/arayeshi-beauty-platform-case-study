from __future__ import annotations

from typing import Any

from django.core.management.base import BaseCommand, CommandError

from discovery.search import reindex_catalog


class Command(BaseCommand):
    help = "Build a versioned catalog search index and atomically switch the read alias."

    def handle(self, *args: Any, **options: Any) -> None:
        try:
            run = reindex_catalog()
        except Exception as error:
            raise CommandError(f"Search reindex failed: {type(error).__name__}: {error}") from error
        self.stdout.write(
            self.style.SUCCESS(
                f"Search index ready: backend={run.backend}, documents={run.document_count}, "
                f"checksum={run.checksum_sha256}."
            )
        )
