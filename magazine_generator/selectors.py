from __future__ import annotations

from datetime import datetime

from django.db.models import QuerySet

from .models import Magazine


def get_published_magazines() -> QuerySet[Magazine]:
    return Magazine.objects.filter(status=Magazine.Status.PUBLISHED)


def filter_magazines(
    *,
    status: str | None = None,
    created_from: datetime | None = None,
    created_to: datetime | None = None,
    created_by_id: int | None = None,
) -> QuerySet[Magazine]:
    qs = Magazine.objects.all()
    if status:
        qs = qs.filter(status=status)
    if created_from:
        qs = qs.filter(created_at__gte=created_from)
    if created_to:
        qs = qs.filter(created_at__lte=created_to)
    if created_by_id:
        qs = qs.filter(created_by_id=created_by_id)
    return qs

