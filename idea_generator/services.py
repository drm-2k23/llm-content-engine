from __future__ import annotations

from django.utils import timezone

from core.llm import get_llm_client

from .models import Idea


def generate_idea_content(*, idea: Idea, prompt: str | None = None) -> Idea:
    client = get_llm_client()
    final_prompt = prompt or f"Generate a detailed article idea for: {idea.title}"
    generated = client.generate_text(final_prompt)
    idea.generated_output = generated
    idea.content = generated
    idea.save(update_fields=["generated_output", "content", "updated_at"])
    return idea


def publish_idea(*, idea: Idea) -> Idea:
    idea.status = Idea.Status.PUBLISHED
    idea.published_at = timezone.now()
    idea.save(update_fields=["status", "published_at", "updated_at"])
    return idea


def save_idea_draft(*, idea: Idea, content: str, edited_output: str | None = None) -> Idea:
    idea.content = content
    if edited_output is not None:
        idea.edited_output = edited_output
    idea.status = Idea.Status.DRAFT
    idea.save(update_fields=["content", "edited_output", "status", "updated_at"])
    return idea

