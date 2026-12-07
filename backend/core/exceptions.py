"""Unified API error shape: code, message, field_errors."""
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler


def api_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return None

    data = response.data
    field_errors = {}
    message = "Request failed"
    code = "error"

    if isinstance(data, dict):
        if "detail" in data:
            message = str(data["detail"])
            code = getattr(data["detail"], "code", None) or _status_code(response.status_code)
            for key, value in data.items():
                if key != "detail":
                    field_errors[key] = value if isinstance(value, list) else [value]
        else:
            field_errors = {
                k: (v if isinstance(v, list) else [v]) for k, v in data.items()
            }
            message = "Validation error"
            code = "validation_error"
    elif isinstance(data, list):
        message = "; ".join(str(x) for x in data)
        code = _status_code(response.status_code)

    response.data = {
        "code": code,
        "message": message,
        "field_errors": field_errors,
    }
    return response


def _status_code(http_status: int) -> str:
    mapping = {
        status.HTTP_400_BAD_REQUEST: "bad_request",
        status.HTTP_401_UNAUTHORIZED: "unauthenticated",
        status.HTTP_403_FORBIDDEN: "forbidden",
        status.HTTP_404_NOT_FOUND: "not_found",
        status.HTTP_409_CONFLICT: "conflict",
        status.HTTP_429_TOO_MANY_REQUESTS: "rate_limited",
    }
    return mapping.get(http_status, "error")
