import threading
from typing import Any

from django.utils.deprecation import MiddlewareMixin

_thread_locals = threading.local()


def get_current_request() -> Any | None:
    return getattr(_thread_locals, "request", None)


def get_current_user() -> Any | None:
    request = get_current_request()
    if request is None:
        return None
    return getattr(request, "user", None)


class AuditMiddleware(MiddlewareMixin):
    """
    Middleware to expose current request/user for audit logging.
    """

    def process_request(self, request):
        _thread_locals.request = request

    def process_response(self, request, response):
        if hasattr(_thread_locals, "request"):
            delattr(_thread_locals, "request")
        return response

