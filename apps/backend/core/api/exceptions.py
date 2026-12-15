from __future__ import annotations

from typing import Any

from rest_framework.response import Response
from rest_framework.views import exception_handler


def problem_details_handler(exc: Exception, context: dict[str, Any]) -> Response | None:
    response = exception_handler(exc, context)
    if response is None:
        return None
    request = context.get("request")
    detail = response.data
    field_errors = detail if isinstance(detail, dict) and "detail" not in detail else None
    message = (
        detail.get("detail", "Request could not be processed")
        if isinstance(detail, dict)
        else str(detail)
    )
    response.data = {
        "type": "about:blank",
        "status": response.status_code,
        "code": getattr(exc, "default_code", "request_error"),
        "message": str(message),
        "field_errors": field_errors,
        "correlation_id": getattr(request, "correlation_id", ""),
        "retryable": response.status_code in {429, 502, 503, 504},
    }
    response.content_type = "application/problem+json"
    return response
