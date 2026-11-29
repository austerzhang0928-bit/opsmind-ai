"""System monitoring API endpoints."""

from fastapi import APIRouter

from app.services.system_monitor import get_system_info


router = APIRouter(
    prefix="/api/v1/system",
    tags=["System Monitoring"],
)


@router.get("/info")
def system_info():
    """Return current system resource information."""
    return get_system_info()
