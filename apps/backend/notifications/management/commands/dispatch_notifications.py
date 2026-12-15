from typing import Any

from django.core.management.base import BaseCommand

from notifications.services import dispatch_pending


class Command(BaseCommand):
    help = "Dispatch pending notification outbox events through the configured adapter."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--limit", type=int, default=100)

    def handle(self, *args: Any, **options: Any) -> None:
        counts = dispatch_pending(limit=max(1, min(options["limit"], 1000)))
        self.stdout.write(f"Notification dispatch: sent={counts['sent']} failed={counts['failed']}")
        if counts["failed"]:
            raise SystemExit(1)
