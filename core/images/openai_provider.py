from __future__ import annotations

from typing import Any

from django.conf import settings
from openai import OpenAI

from .base import ImageProvider


class OpenAIImageProvider(ImageProvider):
    def __init__(self, *, api_key: str | None = None) -> None:
        self.api_key = api_key or settings.OPENAI_API_KEY
        self.client = OpenAI(api_key=self.api_key)

    def generate_images(
        self,
        prompt: str,
        *,
        n: int = 1,
        size: str | None = None,
        **kwargs: Any,
    ) -> list[str]:
        size = size or "1024x1024"
        response = self.client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            n=n,
            size=size,
            **kwargs,
        )
        urls: list[str] = []
        for data in response.data:
            if data.url:
                urls.append(data.url)
        return urls

