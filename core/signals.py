from __future__ import annotations

from typing import Any

from django.db.models.signals import post_delete, pre_save
from django.dispatch import receiver
from django.forms.models import model_to_dict

from .middleware.audit_middleware import get_current_user
from .models import AuditLog, record_audit_log


def _serialize_instance(instance) -> dict[str, Any]:
    try:
        return model_to_dict(instance)
    except Exception:
        return {}


@receiver(pre_save)
def audit_pre_save(sender, instance, **kwargs):
    if not hasattr(instance, "_meta"):
        return
    if sender is AuditLog:
        return
    if not instance.pk:
        return
    try:
        old_instance = sender.objects.get(pk=instance.pk)
    except sender.DoesNotExist:  # type: ignore[attr-defined]
        return
    old_data = _serialize_instance(old_instance)
    new_data = _serialize_instance(instance)
    changes: dict[str, Any] = {}
    for key, old_value in old_data.items():
        new_value = new_data.get(key)
        if old_value != new_value:
            changes[key] = {"old": old_value, "new": new_value}
    if not changes:
        return
    user = get_current_user()
    record_audit_log(
        user=user,
        instance=instance,
        action=AuditLog.ACTION_UPDATE,
        changes=changes,
    )


@receiver(post_delete)
def audit_post_delete(sender, instance, **kwargs):
    if not hasattr(instance, "_meta"):
        return
    if sender is AuditLog:
        return
    user = get_current_user()
    record_audit_log(
        user=user,
        instance=instance,
        action=AuditLog.ACTION_DELETE,
        changes=_serialize_instance(instance),
    )

