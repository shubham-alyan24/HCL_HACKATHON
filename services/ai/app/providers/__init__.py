from app.config import Settings, get_settings
from app.providers.base import AIUnavailable, Provider
from app.providers.mock import MockProvider

from fastapi import Depends


def get_provider(settings: Settings = Depends(get_settings)) -> Provider:
    if settings.ai_provider == "mock":
        return MockProvider()
    from app.providers.groq_provider import GroqProvider

    return GroqProvider(settings)


__all__ = ["AIUnavailable", "Provider", "get_provider"]
