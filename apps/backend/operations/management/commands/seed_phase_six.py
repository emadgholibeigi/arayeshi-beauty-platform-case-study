from typing import Any

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from ._phase_seed import check, seed


class Command(BaseCommand):
    help = "Seed governed Phase 6 fulfillment, returns and finance reference data."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--check", action="store_true")

    @transaction.atomic
    def handle(self, *args: Any, **options: Any) -> None:
        if not options["check"]:
            seed(6)
        failures = check(6)
        if failures:
            raise CommandError(", ".join(failures))
        self.stdout.write(self.style.SUCCESS("Phase 6 seed state is complete."))
