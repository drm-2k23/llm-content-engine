from __future__ import annotations

from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import Category, Idea


User = get_user_model()


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "description", "type", "is_active", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]


class IdeaSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source="category",
        write_only=True,
        required=False,
        allow_null=True,
    )
    created_by = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Idea
        fields = [
            "id",
            "title",
            "slug",
            "content",
            "keywords",
            "category",
            "category_id",
            "status",
            "generated_output",
            "edited_output",
            "metadata",
            "created_by",
            "created_at",
            "updated_at",
            "published_at",
        ]
        read_only_fields = [
            "id",
            "slug",
            "status",
            "generated_output",
            "created_by",
            "created_at",
            "updated_at",
            "published_at",
        ]

    def create(self, validated_data):
        request = self.context.get("request")
        if request and hasattr(request, "user"):
            validated_data["created_by"] = request.user
        return super().create(validated_data)


class IdeaGenerateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        required=False,
        allow_null=True,
    )
    prompt = serializers.CharField(required=False, allow_blank=True)


class IdeaPublishSerializer(serializers.Serializer):
    slug = serializers.SlugField()


class IdeaDraftSerializer(serializers.Serializer):
    content = serializers.CharField()
    edited_output = serializers.CharField(required=False, allow_blank=True)

