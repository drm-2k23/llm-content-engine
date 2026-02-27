from __future__ import annotations

from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action

from core.response import success_response

from .models import Magazine
from .selectors import filter_magazines
from .serializers import (
    MagazineDraftSerializer,
    MagazineGenerateSerializer,
    MagazinePublishSerializer,
    MagazineSerializer,
)
from .services import (
    generate_magazine_content,
    generate_magazine_images,
    publish_magazine,
    save_magazine_draft,
)


class MagazineViewSet(viewsets.ModelViewSet):
    queryset = Magazine.objects.all().select_related("created_by").prefetch_related("images")
    serializer_class = MagazineSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = "slug"
    filterset_fields = ["status", "created_by_id"]
    ordering_fields = ["created_at", "published_at", "title"]

    def get_queryset(self):
        qs = super().get_queryset()
        return filter_magazines().filter(pk__in=qs.values_list("pk", flat=True))

    @action(detail=False, methods=["post"])
    def generate(self, request):
        serializer = MagazineGenerateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        magazine = Magazine.objects.create(
            title=data["title"],
            created_by=request.user,
        )
        generate_magazine_content(
            magazine=magazine,
            prompt=data.get("prompt") or None,
        )
        image_prompt = data.get("image_prompt") or data.get("prompt") or data["title"]
        image_count = data.get("image_count") or 3
        generate_magazine_images(
            magazine=magazine,
            prompt=image_prompt,
            n=image_count,
        )
        return success_response(
            MagazineSerializer(magazine, context={"request": request}).data,
            status_code=status.HTTP_201_CREATED,
        )

    @action(detail=True, methods=["post"])
    def publish(self, request, slug=None):
        magazine = self.get_object()
        publish_magazine(magazine=magazine)
        return success_response(MagazineSerializer(magazine, context={"request": request}).data)

    @action(detail=True, methods=["post"])
    def save_draft(self, request, slug=None):
        magazine = self.get_object()
        serializer = MagazineDraftSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        save_magazine_draft(
            magazine=magazine,
            content=data["content"],
            dynamic_blocks=data["dynamic_blocks"],
        )
        return success_response(MagazineSerializer(magazine, context={"request": request}).data)

