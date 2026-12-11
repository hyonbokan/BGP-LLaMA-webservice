from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter()


@router.get("/health")
async def health():
    return {"status": "ok", "version": get_settings().app_version}
