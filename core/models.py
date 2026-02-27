from django.db import models


class AuditLog(models.Model):
    ACTION_CREATE = "create"
    ACTION_UPDATE = "update"
    ACTION_DELETE = "delete"
    ACTION_CUSTOM = "custom"

    ACTION_CHOICES = [
        (ACTION_CREATE, "Create"),
        (ACTION_UPDATE, "Update"),
        (ACTION_DELETE, "Delete"),
        (ACTION_CUSTOM, "Custom"),
    ]

    action = models.CharField(max_length=32, choices=ACTION_CHOICES)
    model = models.CharField(max_length=255)
    object_id = models.CharField(max_length=64)
    timestamp = models.DateTimeField(auto_now_add=True)
    changes = models.JSONField(default=dict, blank=True)
    request_id = models.CharField(max_length=64, blank=True)

    class Meta:
        ordering = ["-timestamp"]
        indexes = [
            models.Index(fields=["model", "object_id"]),
            models.Index(fields=["timestamp"]),
        ]

    def __str__(self) -> str:
        return f"{self.model}:{self.object_id} {self.action}"


def record_audit_log(
    *,
    user,
    instance,
    action: str,
    changes: dict | None = None,
    request_id: str | None = None,
) -> None:
    """Helper used by signals/services to persist an audit log entry."""
    from django.conf import settings as django_settings
    from django.apps import apps

    if not getattr(django_settings, "ENABLE_AUDIT_LOG", False):
        return

    model = instance._meta  # type: ignore[assignment]
    AuditLog = apps.get_model("core", "AuditLog")  # type: ignore[valid-type]
    AuditLog.objects.create(
        user=user if user and getattr(user, "is_authenticated", False) else None,
        action=action,
        model=f"{model.app_label}.{model.model_name}",
        object_id=str(getattr(instance, "pk", "")),
        changes=changes or {},
        request_id=request_id or "",
    )

