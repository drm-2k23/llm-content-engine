from __future__ import annotations

from typing import Any

import httpx
from django.conf import settings

from .base import LLMClient


class AnthropicClient(LLMClient):
    """
    Minimal HTTP client for Anthropic Claude Messages API.
    """

    API_URL = "https://api.anthropic.com/v1/messages"
    API_VERSION = "2023-06-01"

    def __init__(
        self,
        *,
        api_key: str | None = None,
        default_model: str | None = None,
        default_temperature: float | None = None,
        default_max_tokens: int | None = None,
    ) -> None:
        self.api_key = api_key or getattr(settings, "ANTHROPIC_API_KEY", "")
        self.default_model = default_model or "claude-3-opus-20240229"
        self.default_temperature = (
            default_temperature
            if default_temperature is not None
            else getattr(settings, "DEFAULT_LLM_TEMPERATURE", 0.4)
        )
        self.default_max_tokens = (
            default_max_tokens
            if default_max_tokens is not None
            else getattr(settings, "DEFAULT_LLM_MAX_TOKENS", 2048)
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
        if not self.api_key:
            raise RuntimeError("ANTHROPIC_API_KEY is not configured.")

        model_name = model or self.default_model
        temperature = temperature if temperature is not None else self.default_temperature
        max_tokens = max_tokens if max_tokens is not None else self.default_max_tokens

        payload: dict[str, Any] = {
            "model": model_name,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        }
        payload.update(kwargs)

        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": self.API_VERSION,
            "content-type": "application/json",
        }

        with httpx.Client(timeout=60) as client:
            resp = client.post(self.API_URL, json=payload, headers=headers)
            resp.raise_for_status()
            data = resp.json()

        contents = data.get("content") or []
        if not contents:
            return ""
        first = contents[0]
        if isinstance(first, dict):
            return first.get("text") or ""
        return ""

