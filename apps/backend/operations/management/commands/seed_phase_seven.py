from typing import Any

from ._phase_seed import check, seed
from .seed_phase_six import Command as BaseSeedCommand


class Command(BaseSeedCommand):
    help = "Seed governed Phase 7 sourcing, support and knowledge data."

    def handle(self, *args: Any, **options: Any) -> None:
        if not options["check"]:
            seed(7)
        failures = check(7)
        if failures:
            from django.core.management.base import CommandError

            raise CommandError(", ".join(failures))
        self.stdout.write(self.style.SUCCESS("Phase 7 seed state is complete."))
