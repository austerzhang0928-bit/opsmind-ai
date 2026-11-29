"""OpsMind AI application entry point."""

from datetime import datetime, timezone

from fastapi import FastAPI

from app.api.system import router as system_router


app = FastAPI(
    title="OpsMind AI",
    description=(
        "AI-Powered Infrastructure Monitoring "
        "and Incident Management Platform"
    ),
    version="0.1.0",
)

app.include_router(system_router)


@app.get("/", tags=["General"])
def root():
    return {
        "name": "OpsMind AI",
        "version": "0.1.0",
        "description": "AI-Powered Infrastructure Monitoring",
        "documentation": "/docs",
        "health": "/health",
    }


@app.get("/health", tags=["General"])
def health_check():
    return {
        "status": "healthy",
        "service": "opsmind-ai",
        "version": "0.1.0",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
