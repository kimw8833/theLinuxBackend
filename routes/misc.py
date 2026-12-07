from datetime import datetime, timezone
from fastapi import APIRouter

router = APIRouter()

@router.get("/api/ping")
def ping():
    return {
        "message": "pong",
        "time": datetime.now(timezone.utc).isoformat()
    }