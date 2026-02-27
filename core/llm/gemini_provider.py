from __future__ import annotations

from typing import Any

import httpx
from django.conf import settings

from .base import LLMClient


class GeminiClient(LLMClient):
    """
    Minimal HTTP client for Google Gemini Generative Language API.
    """

    BASE_URL = "https://generativelanguage.googleapis.com/v1"

    def __init__(
        self,
        *,
        api_key: str | None = None,
        default_model: str | None = None,
        default_temperature: float | None = None,
        default_max_tokens: int | None = None,
    ) -> None:
        self.api_key = api_key or getattr(settings, "GEMINI_API_KEY", "")
        self.default_model = default_model or "gemini-1.5-pro"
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
            raise RuntimeError("GEMINI_API_KEY is not configured.")

        model_name = model or self.default_model
        temperature = temperature if temperature is not None else self.default_temperature
        max_tokens = max_tokens if max_tokens is not None else self.default_max_tokens

        url = f"{self.BASE_URL}/models/{model_name}:generateContent"

        payload: dict[str, Any] = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt},
                    ],
                }
            ],
            "generationConfig": {
                "temperature": temperature,
                "maxOutputTokens": max_tokens,
            },
        }
        payload.update(kwargs)

        params = {"key": self.api_key}

        with httpx.Client(timeout=60) as client:
            resp = client.post(url, json=payload, params=params)
            resp.raise_for_status()
            data = resp.json()

        candidates = data.get("candidates") or []
        if not candidates:
            return ""
        content = candidates[0].get("content") or {}
        parts = content.get("parts") or []
        if not parts:
            return ""
        first = parts[0]
        if isinstance(first, dict):
            return first.get("text") or ""
        return ""

