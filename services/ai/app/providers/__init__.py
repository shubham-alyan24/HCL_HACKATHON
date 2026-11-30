from fastapi import Depends

from app.config import Settings, get_settings
from app.providers.base import AIUnavailable, Provider
from app.providers.mock import MockProvider


def _build(name: str, settings: Settings) -> Provider:
    if name == "groq":
        from app.providers.groq_provider import GroqProvider

        return GroqProvider(settings)
    from app.providers.gemini_provider import GeminiProvider

    return GeminiProvider(settings)


def get_provider(settings: Settings = Depends(get_settings)) -> Provider:
    if settings.ai_provider == "mock":
        return MockProvider()
    return _build(settings.ai_provider, settings)


__all__ = ["AIUnavailable", "Provider", "get_provider"]
