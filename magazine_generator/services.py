from __future__ import annotations

from django.conf import settings
from django.utils import timezone

from core.images import get_image_provider
from core.llm import get_llm_client

from .models import Magazine, MagazineImage


def generate_magazine_content(*, magazine: Magazine, prompt: str | None = None) -> Magazine:
    client = get_llm_client()
    final_prompt = prompt or f"Generate a detailed magazine article for: {magazine.title}"
    generated = client.generate_text(final_prompt)
    magazine.content = generated
    magazine.save(update_fields=["content", "updated_at"])
    return magazine


def generate_magazine_images(*, magazine: Magazine, prompt: str, n: int = 3) -> list[MagazineImage]:
    provider = get_image_provider()
    if provider is None:
        return []
    urls = provider.generate_images(prompt=prompt, n=n)
    images: list[MagazineImage] = []
    for idx, url in enumerate(urls):
        images.append(
            MagazineImage.objects.create(
                magazine=magazine,
                image_url=url,
                prompt=prompt,
                provider=getattr(settings, "IMAGE_PROVIDER", "openai"),
                ordering=idx,
            )
        )
    return images


def publish_magazine(*, magazine: Magazine) -> Magazine:
    magazine.status = Magazine.Status.PUBLISHED
    magazine.published_at = timezone.now()
    magazine.save(update_fields=["status", "published_at", "updated_at"])
    return magazine


def save_magazine_draft(
    *,
    magazine: Magazine,
    content: str,
    dynamic_blocks,
) -> Magazine:
    magazine.content = content
    magazine.dynamic_blocks = dynamic_blocks
    magazine.status = Magazine.Status.DRAFT
    magazine.save(update_fields=["content", "dynamic_blocks", "status", "updated_at"])
    return magazine

