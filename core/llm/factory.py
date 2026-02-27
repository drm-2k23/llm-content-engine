from __future__ import annotations

from django.conf import settings

from .anthropic_provider import AnthropicClient
from .base import LLMClient
from .cursor_provider import CursorClient
from .gemini_provider import GeminiClient
from .local_provider import LocalLLMClient
from .openai_provider import OpenAIClient


def get_llm_client() -> LLMClient:
    provider = getattr(settings, "LLM_PROVIDER", "openai").lower()

    if provider == "openai":
        return OpenAIClient()
    if provider == "anthropic":
        return AnthropicClient()
    if provider == "gemini":
        return GeminiClient()
    if provider in {"local", "ollama"}:
        return LocalLLMClient()
    if provider == "cursor":
        return CursorClient()
    raise ValueError(f"Unsupported LLM_PROVIDER: {provider}")

