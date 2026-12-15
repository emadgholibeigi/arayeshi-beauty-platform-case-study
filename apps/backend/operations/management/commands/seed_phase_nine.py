from typing import Any

from ._phase_seed import check, seed
from .seed_phase_eight import Command as BaseSeedCommand


class Command(BaseSeedCommand):
    help = "Seed governed Phase 9 KPI, risk and configuration data."

    def handle(self, *args: Any, **options: Any) -> None:
        if not options["check"]:
            seed(9)
        failures = check(9)
        if failures:
            from django.core.management.base import CommandError

            raise CommandError(", ".join(failures))
        self.stdout.write(self.style.SUCCESS("Phase 9 seed state is complete."))
