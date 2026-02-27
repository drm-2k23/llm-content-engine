from __future__ import annotations

from typing import Any

from django.conf import settings

from .base import LLMClient
from .openai_provider import OpenAIClient


class CursorClient(LLMClient):
    """
    Simple adapter that reuses the OpenAI client while allowing a distinct
    `LLM_PROVIDER=cursor` value and model configuration.
    """

    def __init__(
        self,
        *,
        api_key: str | None = None,
        default_model: str | None = None,
        default_temperature: float | None = None,
        default_max_tokens: int | None = None,
    ) -> None:
        key = api_key or getattr(settings, "CURSOR_API_KEY", "") or getattr(
            settings,
            "OPENAI_API_KEY",
            "",
        )
        model = default_model or getattr(settings, "DEFAULT_LLM_MODEL", "")
        self._client = OpenAIClient(
            api_key=key or None,
            default_model=model or None,
            default_temperature=default_temperature,
            default_max_tokens=default_max_tokens,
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
        return self._client.generate_text(
            prompt,
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs,
        )

