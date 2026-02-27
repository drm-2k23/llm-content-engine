from __future__ import annotations

from datetime import datetime
from typing import Iterable

from django.db.models import QuerySet

from .models import Idea


def get_published_ideas() -> QuerySet[Idea]:
    return Idea.objects.filter(status=Idea.Status.PUBLISHED)


def filter_ideas(
    *,
    category_ids: Iterable[int] | None = None,
    status: str | None = None,
    created_from: datetime | None = None,
    created_to: datetime | None = None,
    created_by_id: int | None = None,
) -> QuerySet[Idea]:
    qs = Idea.objects.all()
    if category_ids:
        qs = qs.filter(category_id__in=list(category_ids))
    if status:
        qs = qs.filter(status=status)
    if created_from:
        qs = qs.filter(created_at__gte=created_from)
    if created_to:
        qs = qs.filter(created_at__lte=created_to)
    if created_by_id:
        qs = qs.filter(created_by_id=created_by_id)
    return qs

