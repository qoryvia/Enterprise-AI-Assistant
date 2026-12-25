import uvicorn

from fastapi import FastAPI

from app.core.config import settings
from app.core.logging import configure_logging
from app.api.router import api_router


logger = configure_logging(settings.log_level)


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Enterprise AI Assistant API",
    docs_url="/docs",
    redoc_url="/redoc"
)


app.include_router(
    api_router,
    prefix=settings.api_v1_prefix
)


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Welcome to Enterprise AI Assistant",
        "version": settings.app_version,
        "status": "running"
    }


@app.on_event("startup")
async def startup_event():
    logger.info("Enterprise AI Assistant backend started")


@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Enterprise AI Assistant backend stopped")


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.reload
    )