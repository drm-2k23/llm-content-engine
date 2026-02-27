from __future__ import annotations

from typing import Any

from .base import ImageProvider


class StabilityImageProvider(ImageProvider):
    """
    Placeholder for Stability.ai image generation.
    """

    def generate_images(
        self,
        prompt: str,
        *,
        n: int = 1,
        size: str | None = None,
        **kwargs: Any,
    ) -> list[str]:
        raise NotImplementedError("Stability image provider is not yet implemented.")

