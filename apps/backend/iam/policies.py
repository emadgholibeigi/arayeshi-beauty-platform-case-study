from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from django.db.models import Q
from django.utils import timezone

from .models import RoleAssignment, User


@dataclass(frozen=True)
class PolicyDecision:
    allowed: bool
    permission: str
    matched_role: str | None = None
    matched_scope: str | None = None
    reason: str = "deny_by_default"


def evaluate_access(
    *, user: User, resource: str, action: str, attributes: dict[str, Any] | None = None
) -> PolicyDecision:
    permission_code = f"{resource}:{action}"
    now = timezone.now()
    assignments = (
        RoleAssignment.objects.select_related("role")
        .prefetch_related("role__permissions")
        .filter(user=user, suspended_at__isnull=True, valid_from__lte=now)
        .filter(Q(valid_to__isnull=True) | Q(valid_to__gt=now))
    )
    requested = attributes or {}
    for assignment in assignments:
        if not assignment.role.permissions.filter(code=permission_code).exists():
            continue
        if assignment.scope_type == "global" or assignment.scope_id == "*":
            return PolicyDecision(
                True, permission_code, assignment.role.code, "global:*", "role_permission"
            )
        request_scope = str(requested.get(assignment.scope_type, ""))
        if request_scope and request_scope == assignment.scope_id:
            return PolicyDecision(
                True,
                permission_code,
                assignment.role.code,
                f"{assignment.scope_type}:{assignment.scope_id}",
                "role_permission_and_scope",
            )
    return PolicyDecision(False, permission_code)


def user_requires_mfa(user: User) -> bool:
    now = timezone.now()
    return (
        RoleAssignment.objects.filter(
            user=user,
            suspended_at__isnull=True,
            valid_from__lte=now,
            role__requires_mfa=True,
        )
        .filter(Q(valid_to__isnull=True) | Q(valid_to__gt=now))
        .exists()
    )
