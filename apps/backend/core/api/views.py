from django.core.cache import cache
from django.db import connection
from drf_spectacular.utils import extend_schema
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import LiveHealthSerializer, ReadyHealthSerializer


class HealthLiveView(APIView):  # type: ignore[misc]
    authentication_classes: list[type] = []
    permission_classes = [AllowAny]

    @extend_schema(responses={200: LiveHealthSerializer})
    def get(self, request: Request) -> Response:
        return Response({"status": "ok", "service": "backend", "check": "live"})


class HealthReadyView(APIView):  # type: ignore[misc]
    authentication_classes: list[type] = []
    permission_classes = [AllowAny]

    @extend_schema(responses={200: ReadyHealthSerializer, 503: ReadyHealthSerializer})
    def get(self, request: Request) -> Response:
        dependencies: dict[str, str] = {}
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()
            dependencies["database"] = "ok"
        except Exception:  # pragma: no cover - production dependency failure path
            dependencies["database"] = "error"

        try:
            cache.set("health-ready", "ok", timeout=5)
            dependencies["cache"] = "ok" if cache.get("health-ready") == "ok" else "error"
        except Exception:  # pragma: no cover - production dependency failure path
            dependencies["cache"] = "error"

        ready = all(value == "ok" for value in dependencies.values())
        return Response(
            {"status": "ok" if ready else "error", "dependencies": dependencies},
            status=200 if ready else 503,
        )
