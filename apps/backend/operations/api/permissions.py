from __future__ import annotations

from typing import Any

from rest_framework.permissions import BasePermission

from iam.policies import evaluate_access


class HasAnyOperationPermission(BasePermission):  # type: ignore[misc]
    message = "This operation requires an assigned, in-scope role."

    def has_permission(self, request: Any, view: Any) -> bool:
        user = request.user
        if not getattr(user, "is_authenticated", False):
            return False
        if getattr(user, "is_superuser", False):
            return True
        for code in getattr(view, "required_permissions", ()):
            resource, action = code.split(":", 1)
            if evaluate_access(user=user, resource=resource, action=action).allowed:
                return True
        return False
