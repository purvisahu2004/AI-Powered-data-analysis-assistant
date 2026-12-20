
from fastapi import APIRouter, Query

from app.services.history_service import (
    get_query_history,
    get_query_suggestions
)

router = APIRouter(
    prefix="/api/history",
    tags=["Query History"]
)


@router.get("/")
def read_query_history(
    limit: int = Query(default=20, ge=1, le=100)
):
    return {
        "success": True,
        "history": get_query_history(limit)
    }


@router.get("/suggestions")
def read_query_suggestions(
    q: str = Query(min_length=2),
    limit: int = Query(default=5, ge=1, le=20)
):
    return {
        "success": True,
        "suggestions": get_query_suggestions(q, limit)
    }
