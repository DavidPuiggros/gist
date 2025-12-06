from datetime import datetime

from fastapi import APIRouter

router = APIRouter()


@router.get("/now", summary="Get current UTC time")
def get_current_time() -> str:
    """Return current UTC time."""
    return datetime.utcnow().isoformat()  # noqa: DTZ003
