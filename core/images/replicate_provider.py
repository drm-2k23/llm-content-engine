from __future__ import annotations

from typing import Any

from .base import ImageProvider


class ReplicateImageProvider(ImageProvider):
    """
    Placeholder for Replicate image generation.
    """

    def generate_images(
        self,
        prompt: str,
        *,
        n: int = 1,
        size: str | None = None,
        **kwargs: Any,
    ) -> list[str]:
        raise NotImplementedError("Replicate image provider is not yet implemented.")

