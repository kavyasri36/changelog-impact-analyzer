from typing import Annotated

from fastapi import Depends, FastAPI
from pydantic import BaseModel

from .config import Settings, get_settings

SettingsDep = Annotated[Settings, Depends(get_settings)]

app = FastAPI(title = "Changelog Q&A")

class HealthResponse(BaseModel):
    status : str
    env : str

@app.get("/health", response_model = HealthResponse)
async def health(settings:SettingsDep) -> HealthResponse:
    return HealthResponse(status = "ok", env = settings.app_env)