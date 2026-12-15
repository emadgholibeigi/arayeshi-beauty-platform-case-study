from typing import Any

from django.core.management.base import BaseCommand

from commerce.services import expire_reservations


class Command(BaseCommand):
    help = "Release expired checkout inventory, preorder capacity and promotion budget."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--limit", type=int, default=500)

    def handle(self, *args: Any, **options: Any) -> None:
        count = expire_reservations(limit=max(1, min(options["limit"], 5000)))
        self.stdout.write(self.style.SUCCESS(f"Released {count} expired checkout(s)."))
