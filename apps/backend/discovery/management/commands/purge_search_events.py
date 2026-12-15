from __future__ import annotations

from typing import Any

from django.core.management.base import BaseCommand
from django.utils import timezone

from discovery.models import SearchEvent


class Command(BaseCommand):
    help = "Purge expired search analytics according to the configured retention window."

    def handle(self, *args: Any, **options: Any) -> None:
        expired = SearchEvent.objects.filter(retention_expires_at__lte=timezone.now())
        count = expired.count()
        # Retention is the only authorized direct deletion path for immutable events.
        expired.delete()
        self.stdout.write(self.style.SUCCESS(f"Purged {count} expired search events."))
