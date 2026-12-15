from typing import Any

from ._phase_seed import check, seed
from .seed_phase_nine import Command as BaseSeedCommand


class Command(BaseSeedCommand):
    help = "Seed Phase 10 traceability, parity, drill and release-readiness evidence."

    def handle(self, *args: Any, **options: Any) -> None:
        if not options["check"]:
            seed(10)
        failures = check(10)
        if failures:
            from django.core.management.base import CommandError

            raise CommandError(", ".join(failures))
        self.stdout.write(self.style.SUCCESS("Phase 10 seed state is complete."))
