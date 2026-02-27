from __future__ import annotations

from typing import Any

import httpx
from django.conf import settings

from .base import LLMClient


class LocalLLMClient(LLMClient):
    """
    Simple HTTP client for a local LLM endpoint (e.g. Ollama).
    """

    def __init__(self, *, base_url: str | None = None) -> None:
        self.base_url = base_url or getattr(settings, "OLLAMA_BASE_URL", "")

    def generate_text(
        self,
        prompt: str,
        *,
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        **kwargs: Any,
    ) -> str:
        if not self.base_url:
            raise RuntimeError("OLLAMA_BASE_URL is not configured.")
        payload: dict[str, Any] = {"prompt": prompt}
        if model:
            payload["model"] = model
        if temperature is not None:
            payload["temperature"] = temperature
        if max_tokens is not None:
            payload["max_tokens"] = max_tokens
        payload.update(kwargs)
        with httpx.Client(base_url=self.base_url, timeout=60) as client:
            resp = client.post("/generate", json=payload)
            resp.raise_for_status()
            data = resp.json()
        return data.get("text") or data.get("output") or ""

