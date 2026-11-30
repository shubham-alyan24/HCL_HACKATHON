from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_ENV = Path(__file__).resolve().parents[3] / ".env"


class Settings(BaseSettings):
    """Read from environment variables (and the repo-root .env in local development)."""

    model_config = SettingsConfigDict(env_file=ROOT_ENV, extra="ignore")

    ai_provider: Literal["groq", "mock"] = "mock"
    groq_api_key: str = ""
    groq_text_model: str = "openai/gpt-oss-120b"
    groq_vision_model: str = ""
    ai_internal_token: str = ""
    ai_timeout_seconds: float = 20.0


@lru_cache
def get_settings() -> Settings:
    return Settings()
