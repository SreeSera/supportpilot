from fastapi import FastAPI

from app.api.routes import tickets
from app.core.config import settings
from app.core.logging import setup_logging
from app.exceptions.handlers import register_exception_handlers
from app.middleware.request_logging import request_logging_middleware

setup_logging()

app = FastAPI(title=settings.app_name)
register_exception_handlers(app)
app.middleware("http")(request_logging_middleware)
app.include_router(tickets.router)


@app.get("/health")
def health():
    return {"status": "ok", "environment": settings.environment}