from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, HTMLResponse
from models.schemas import URLIn
from services.shortener import create_short_link, get_link, register_click
from services.qr import to_b64_png
from settings import settings

router = APIRouter(tags=["web"])

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return request.app.state.templates.TemplateResponse("index.html", {"request": request})

@router.post("/create", response_class=HTMLResponse)
async def create(request: Request, url: str = Form(...)):
    try:
        _ = URLIn(url=url)  # pydantic validation
    except Exception:
        return request.app.state.templates.TemplateResponse(
            "index.html", {"request": request, "error": "Invalid URL"}
        )

    short_id, short_url = create_short_link(url, settings.BASE_URL)
    qr_b64 = to_b64_png(short_url)
    return request.app.state.templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "short_url": short_url,
            "qr_image": qr_b64,
            "adsense_client": settings.ADSENSE_CLIENT_ID,
            "adsense_slot": settings.ADSENSE_SLOT,
            "donate_provider": settings.DONATE_PROVIDER,
            "paypal_email": settings.PAYPAL_BUSINESS_EMAIL,
        },
    )

@router.get("/{short_id}")
async def redirect(short_id: str):
    row = get_link(short_id)
    if not row:
        return RedirectResponse("/", status_code=302)
    register_click(short_id)
    return RedirectResponse(row["target_url"], status_code=302)
