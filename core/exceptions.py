from typing import Any

from django.utils.translation import gettext_lazy as _
from rest_framework import exceptions, status
from rest_framework.response import Response


class DomainError(exceptions.APIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = _("A domain error occurred.")
    default_code = "domain_error"


def custom_exception_handler(exc: Exception, context: dict[str, Any]) -> Response | None:
    from rest_framework.views import exception_handler as drf_exception_handler

    response = drf_exception_handler(exc, context)

    if response is None:
        if isinstance(exc, DomainError):
            data = {
                "success": False,
                "error": {
                    "code": exc.default_code,
                    "message": str(exc.detail),
                },
            }
            return Response(data, status=exc.status_code)
        return None

    data = {
        "success": False,
        "error": {
            "code": getattr(exc, "default_code", "error"),
            "message": response.data,
        },
    }
    response.data = data
    return response

