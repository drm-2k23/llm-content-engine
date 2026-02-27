from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class ImageProvider(ABC):
    @abstractmethod
    def generate_images(
        self,
        prompt: str,
        *,
        n: int = 1,
        size: str | None = None,
        **kwargs: Any,
    ) -> list[str]:
        """
        Return a list of image URLs.
        """

