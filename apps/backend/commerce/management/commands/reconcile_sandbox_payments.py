from datetime import date
from typing import Any

from django.core.management.base import BaseCommand
from django.utils import timezone

from commerce.services import reconcile_sandbox


class Command(BaseCommand):
    help = "Reconcile captured sandbox payment attempts against a generated statement."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--date", dest="statement_date")
        parser.add_argument("--check", action="store_true")

    def handle(self, *args: Any, **options: Any) -> None:
        statement_date = (
            date.fromisoformat(options["statement_date"])
            if options["statement_date"]
            else timezone.localdate()
        )
        run = reconcile_sandbox(statement_date=statement_date)
        if options["check"] and run.variance_count:
            self.stderr.write(
                self.style.ERROR(f"Sandbox reconciliation has {run.variance_count} variance(s).")
            )
            raise SystemExit(1)
        self.stdout.write(
            self.style.SUCCESS(
                f"Sandbox reconciliation {run.status}: {run.matched_count}/{run.expected_count}."
            )
        )
