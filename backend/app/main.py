"""
Mirrorwebs Web API — Main Application Entrypoint.
"""

import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.database import init_db
from app.api.endpoints import router

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="FastAPI backend to capture client messages and notify the company email.",
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    """Run migrations on app startup."""
    logger.info("Initializing database and running migrations...")
    try:
        init_db()
        logger.info("Database setup successful!")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")


@app.get("/")
def read_root():
    """Service status checking endpoint."""
    return {
        "status": "online",
        "app_name": settings.app_name,
        "version": settings.app_version,
    }

# Include api endpoints
app.include_router(router)
