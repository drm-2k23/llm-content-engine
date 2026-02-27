from typing import Any

from rest_framework.response import Response


def success_response(data: Any, *, message: str | None = None, status_code: int = 200) -> Response:
    payload: dict[str, Any] = {
        "success": True,
        "data": data,
    }
    if message:
        payload["message"] = message
    return Response(payload, status=status_code)


def error_response(
    code: str,
    message: str,
    *,
    details: Any | None = None,
    status_code: int = 400,
) -> Response:
    payload: dict[str, Any] = {
        "success": False,
        "error": {
            "code": code,
            "message": message,
        },
    }
    if details is not None:
        payload["error"]["details"] = details
    return Response(payload, status=status_code)

