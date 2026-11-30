from fastapi import Depends, FastAPI

from app.config import Settings, get_settings
from app.security import require_internal_token

app = FastAPI(title="OnboardCheck AI service", version="0.1.0")


@app.get("/health")
def health(settings: Settings = Depends(get_settings)) -> dict:
    return {"ok": True, "service": "ai", "provider": settings.ai_provider}


@app.get("/ping", dependencies=[Depends(require_internal_token)])
def ping() -> dict:
    """Authenticated no-op, used to check the API ↔ AI service wiring."""
    return {"ok": True}
