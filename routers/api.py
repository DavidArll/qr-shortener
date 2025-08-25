from fastapi import APIRouter, HTTPException
from models.schemas import URLIn, ShortenResult, StatsOut
from services.shortener import create_short_link, get_link
from services.qr import to_b64_png
from settings import settings

router = APIRouter(prefix="/api/v1", tags=["api"])

@router.post("/shorten", response_model=ShortenResult)
async def api_shorten(payload: URLIn):
    short_id, short_url = create_short_link(payload.url, settings.BASE_URL)
    qr = to_b64_png(short_url)
    return ShortenResult(id=short_id, short_url=short_url, qr_b64_png=qr)

@router.get("/stats/{short_id}", response_model=StatsOut)
async def api_stats(short_id: str):
    row = get_link(short_id)
    if not row:
        raise HTTPException(status_code=404, detail="Not found")
    return StatsOut(
        id=row["id"], target_url=row["target_url"], clicks=row["clicks"],
        created_at=row["created_at"], last_click_at=row["last_click_at"],
    )

@router.get("/qrcode")
async def api_qrcode(data: str):
    return {"b64_png": to_b64_png(data)}
