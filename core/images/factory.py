from __future__ import annotations

from django.conf import settings

from .base import ImageProvider
from .openai_provider import OpenAIImageProvider
from .replicate_provider import ReplicateImageProvider
from .stability_provider import StabilityImageProvider


def get_image_provider() -> ImageProvider | None:
    if not getattr(settings, "ENABLE_IMAGE_GENERATION", False):
        return None

    provider = getattr(settings, "IMAGE_PROVIDER", "openai").lower()

    if provider == "openai":
        return OpenAIImageProvider()
    if provider == "stability":
        return StabilityImageProvider()
    if provider == "replicate":
        return ReplicateImageProvider()
    raise ValueError(f"Unsupported IMAGE_PROVIDER: {provider}")

