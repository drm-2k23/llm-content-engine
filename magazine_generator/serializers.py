from __future__ import annotations

from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import Magazine, MagazineImage


User = get_user_model()


class MagazineImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = MagazineImage
        fields = ["id", "image_url", "prompt", "provider", "metadata", "ordering"]
        read_only_fields = ["id"]


class MagazineSerializer(serializers.ModelSerializer):
    images = MagazineImageSerializer(many=True, read_only=True)
    created_by = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Magazine
        fields = [
            "id",
            "title",
            "slug",
            "content",
            "status",
            "llm_provider",
            "metadata",
            "dynamic_blocks",
            "created_by",
            "created_at",
            "updated_at",
            "published_at",
            "images",
        ]
        read_only_fields = [
            "id",
            "slug",
            "status",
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


class MagazineGenerateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    prompt = serializers.CharField(required=False, allow_blank=True)
    image_prompt = serializers.CharField(required=False, allow_blank=True)
    image_count = serializers.IntegerField(required=False, min_value=1, max_value=10)


class MagazinePublishSerializer(serializers.Serializer):
    slug = serializers.SlugField()


class MagazineDraftSerializer(serializers.Serializer):
    content = serializers.CharField()
    dynamic_blocks = serializers.JSONField()

