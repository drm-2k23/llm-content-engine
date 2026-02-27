from __future__ import annotations

from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action

from core.response import success_response

from .models import Category, Idea
from .selectors import filter_ideas
from .serializers import (
    CategorySerializer,
    IdeaDraftSerializer,
    IdeaGenerateSerializer,
    IdeaPublishSerializer,
    IdeaSerializer,
)
from .services import generate_idea_content, publish_idea, save_idea_draft


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]


class IdeaViewSet(viewsets.ModelViewSet):
    queryset = Idea.objects.all().select_related("category", "created_by")
    serializer_class = IdeaSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = "slug"
    filterset_fields = ["status", "category_id", "created_by_id"]
    ordering_fields = ["created_at", "published_at", "title"]

    def get_queryset(self):
        qs = super().get_queryset()
        return filter_ideas().filter(pk__in=qs.values_list("pk", flat=True))

    @action(detail=False, methods=["post"])
    def generate(self, request):
        serializer = IdeaGenerateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        idea = Idea.objects.create(
            title=data["title"],
            category=data.get("category_id"),
            created_by=request.user,
        )
        idea = generate_idea_content(idea=idea, prompt=data.get("prompt") or None)
        return success_response(IdeaSerializer(idea, context={"request": request}).data, status_code=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"])
    def publish(self, request, slug=None):
        idea = self.get_object()
        publish_idea(idea=idea)
        return success_response(IdeaSerializer(idea, context={"request": request}).data)

    @action(detail=True, methods=["post"])
    def save_draft(self, request, slug=None):
        idea = self.get_object()
        serializer = IdeaDraftSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        save_idea_draft(
            idea=idea,
            content=data["content"],
            edited_output=data.get("edited_output"),
        )
        return success_response(IdeaSerializer(idea, context={"request": request}).data)

