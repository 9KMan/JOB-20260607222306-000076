"""API routes module."""
from datetime import datetime
from typing import Dict, Any

from fastapi import APIRouter

router = APIRouter()


@router.get("/status")
async def get_status() -> Dict[str, Any]:
    """
    Get API status.
    
    Returns the current status of the API service.
    """
    return {
        "status": "operational",
        "service": "data-pipeline-api",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0"
    }