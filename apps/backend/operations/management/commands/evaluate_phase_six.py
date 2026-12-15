import json
from typing import Any

from django.core.management.base import BaseCommand, CommandError

from ._phase_evaluate import evaluate, write_report


class Command(BaseCommand):
    help = "Evaluate Phase 6 exit gates."
    phase = 6

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--output")
        parser.add_argument("--check", action="store_true")

    def handle(self, *args: Any, **options: Any) -> None:
        report = evaluate(self.phase)
        write_report(report, options["output"])
        self.stdout.write(json.dumps(report, ensure_ascii=False, indent=2))
        if options["check"] and not report["passed"]:
            failed = [key for key, value in report["gates"].items() if not value["passed"]]
            raise CommandError(f"Phase {self.phase} gates failed: {', '.join(failed)}")
        self.stdout.write(self.style.SUCCESS(f"Phase {self.phase} evaluation passed."))
