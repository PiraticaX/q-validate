from fastapi import APIRouter
from datetime import datetime, timezone

router = APIRouter()


@router.get("/")
def health_check():
    """
    Liveness & readiness probe for Q-Validate backend.
    """
    return {
        "status": "ok",
        "service": "q-validate-backend",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

