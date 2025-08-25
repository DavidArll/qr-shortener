from pydantic import BaseModel
import os

class Settings(BaseModel):
    BASE_URL: str = os.getenv("BASE_URL", "http://localhost:8000")
    ADSENSE_CLIENT_ID: str = os.getenv("ADSENSE_CLIENT_ID", "")
    ADSENSE_SLOT: str = os.getenv("ADSENSE_SLOT", "")
    DONATE_PROVIDER: str = os.getenv("DONATE_PROVIDER", "paypal")
    PAYPAL_BUSINESS_EMAIL: str = os.getenv("PAYPAL_BUSINESS_EMAIL", "")
    RATE_LIMIT_WINDOW_SEC: int = int(os.getenv("RATE_LIMIT_WINDOW_SEC", "60"))
    RATE_LIMIT_MAX_REQUESTS: int = int(os.getenv("RATE_LIMIT_MAX_REQUESTS", "120"))

settings = Settings()
