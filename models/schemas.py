from pydantic import BaseModel, HttpUrl, Field

class URLIn(BaseModel):
    url: HttpUrl

class ShortenResult(BaseModel):
    id: str = Field(description="Short identifier")
    short_url: str
    qr_b64_png: str | None = None

class StatsOut(BaseModel):
    id: str
    target_url: str
    clicks: int
    created_at: str
    last_click_at: str | None = None
