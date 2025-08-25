from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from loguru import logger

from settings import settings
from database import init_db
from routers import web as web_router
from routers import api as api_router

app = FastAPI(title="QR Shortener")

# Templates & static
app.mount("/static", StaticFiles(directory="static"), name="static")
app.state.templates = Jinja2Templates(directory="templates")

# Init DB
init_db()

# Routers
app.include_router(web_router.router)
app.include_router(api_router.router)

# Basic health check
@app.get("/healthz")
async def healthz():
    logger.info("health check ok")
    return {"status": "ok"}
