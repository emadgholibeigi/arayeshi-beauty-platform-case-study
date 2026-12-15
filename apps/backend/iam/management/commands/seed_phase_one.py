from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils.dateparse import parse_datetime

from iam.models import ConsentDocument, Permission, Role, RolePermission
from notifications.models import NotificationTemplate


def data_dir() -> Path:
    return settings.BASE_DIR.parents[1] / "data" / "phase-1"


def load_json(name: str) -> Any:
    path = data_dir() / name
    if not path.is_file():
        raise CommandError(f"Required Phase 1 data file is missing: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


class Command(BaseCommand):
    help = "Idempotently seed the approved Phase 1 IAM matrix and consent registry."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument(
            "--check",
            action="store_true",
            help="Validate that database state matches the seed without writing.",
        )

    @transaction.atomic
    def handle(self, *args: Any, **options: Any) -> None:
        iam = load_json("iam_seed.json")
        consent_documents = load_json("consent_documents.json")
        if options["check"]:
            self._check(iam, consent_documents)
            self.stdout.write(self.style.SUCCESS("Phase 1 seed state is complete."))
            return

        permissions: dict[str, Permission] = {}
        for code, resource, action in iam["permissions"]:
            permission, _ = Permission.objects.update_or_create(
                code=code,
                defaults={"resource": resource, "action": action},
            )
            permissions[code] = permission

        for item in iam["roles"]:
            role, _ = Role.objects.update_or_create(
                code=item["code"],
                defaults={
                    "name": item["name"],
                    "risk_level": item["risk"],
                    "requires_mfa": item["mfa"],
                },
            )
            desired = [permissions[code] for code in item["permissions"]]
            RolePermission.objects.filter(role=role).exclude(
                permission_id__in=[permission.id for permission in desired]
            ).delete()
            for permission in desired:
                RolePermission.objects.get_or_create(role=role, permission=permission)

        for item in consent_documents:
            effective_at = parse_datetime(item["effective_at"])
            if effective_at is None:
                raise CommandError(f"Invalid effective_at for {item['purpose']}:{item['version']}")
            ConsentDocument.objects.update_or_create(
                purpose=item["purpose"],
                version=item["version"],
                locale=item["locale"],
                defaults={
                    "title": item["title"],
                    "content_url": item["content_url"],
                    "content_hash": item["content_hash"],
                    "required": item["required"],
                    "effective_at": effective_at,
                    "retired_at": None,
                },
            )
        for channel, subject, body in (
            ("email", "کد ورود آرایشی", "کد یک‌بارمصرف شما: {{code}}"),
            ("sms", "", "کد ورود آرایشی: {{code}}"),
        ):
            NotificationTemplate.objects.update_or_create(
                code="identity_otp",
                channel=channel,
                locale="fa-IR",
                version=1,
                defaults={
                    "subject": subject,
                    "body": body,
                    "required_variables": ["code"],
                    "active": True,
                },
            )
        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {len(permissions)} permissions, {len(iam['roles'])} roles and "
                f"{len(consent_documents)} consent documents."
            )
        )

    def _check(self, iam: dict[str, Any], consent_documents: list[dict[str, Any]]) -> None:
        expected_permissions = {item[0] for item in iam["permissions"]}
        missing_permissions = expected_permissions - set(
            Permission.objects.filter(code__in=expected_permissions).values_list("code", flat=True)
        )
        expected_roles = {item["code"] for item in iam["roles"]}
        missing_roles = expected_roles - set(
            Role.objects.filter(code__in=expected_roles).values_list("code", flat=True)
        )
        role_mismatches = []
        for item in iam["roles"]:
            role = Role.objects.filter(code=item["code"]).prefetch_related("permissions").first()
            if role is None:
                continue
            actual_permissions = set(role.permissions.values_list("code", flat=True))
            if (
                actual_permissions != set(item["permissions"])
                or role.requires_mfa != item["mfa"]
                or role.risk_level != item["risk"]
            ):
                role_mismatches.append(item["code"])
        missing_consents = [
            f"{item['purpose']}:{item['version']}:{item['locale']}"
            for item in consent_documents
            if not ConsentDocument.objects.filter(
                purpose=item["purpose"],
                version=item["version"],
                locale=item["locale"],
            ).exists()
        ]
        missing_templates = [
            channel
            for channel in ("email", "sms")
            if not NotificationTemplate.objects.filter(
                code="identity_otp",
                channel=channel,
                locale="fa-IR",
                active=True,
            ).exists()
        ]
        if (
            missing_permissions
            or missing_roles
            or role_mismatches
            or missing_consents
            or missing_templates
        ):
            raise CommandError(
                "Phase 1 seed is incomplete. "
                f"permissions={sorted(missing_permissions)}, roles={sorted(missing_roles)}, "
                f"role_mismatches={sorted(role_mismatches)}, consents={missing_consents}, "
                f"notification_templates={missing_templates}"
            )
