from typing import Any

from ._phase_seed import check, seed
from .seed_phase_seven import Command as BaseSeedCommand


class Command(BaseSeedCommand):
    help = "Seed governed Phase 8 assistant policy, knowledge and evaluation data."

    def handle(self, *args: Any, **options: Any) -> None:
        if not options["check"]:
            seed(8)
        failures = check(8)
        if failures:
            from django.core.management.base import CommandError

            raise CommandError(", ".join(failures))
        self.stdout.write(self.style.SUCCESS("Phase 8 seed state is complete."))
