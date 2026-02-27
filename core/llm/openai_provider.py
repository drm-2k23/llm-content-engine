from __future__ import annotations

from typing import Any

from django.conf import settings
from openai import OpenAI

from .base import LLMClient


class OpenAIClient(LLMClient):
    def __init__(
        self,
        *,
        api_key: str | None = None,
        default_model: str | None = None,
        default_temperature: float | None = None,
        default_max_tokens: int | None = None,
    ) -> None:
        self.api_key = api_key or settings.OPENAI_API_KEY
        self.client = OpenAI(api_key=self.api_key)
        self.default_model = default_model or getattr(settings, "DEFAULT_LLM_MODEL", "")
        self.default_temperature = default_temperature or getattr(
            settings,
            "DEFAULT_LLM_TEMPERATURE",
            0.4,
        )
        self.default_max_tokens = default_max_tokens or getattr(
            settings,
            "DEFAULT_LLM_MAX_TOKENS",
            2048,
        )

    def generate_text(
        self,
        prompt: str,
        *,
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        **kwargs: Any,
    ) -> str:
        model_name = model or self.default_model
        temperature = temperature if temperature is not None else self.default_temperature
        max_tokens = max_tokens if max_tokens is not None else self.default_max_tokens

        response = self.client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": "You are a helpful writing assistant."},
                {"role": "user", "content": prompt},
            ],
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs,
        )
        return response.choices[0].message.content or ""

