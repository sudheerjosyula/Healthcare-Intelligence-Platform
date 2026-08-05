from fastapi import FastAPI

from app.core.settings import settings

app = FastAPI(
    title=settings.app_name,
    description="Enterprise AI Platform for Clinical Data Engineering",
    version=settings.app_version,
)

@app.get("/")
def root():
    return {
        "application": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env,
        "debug": settings.app_debug,
        "status": "Running",
    }

@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "environment": settings.app_env,
    }