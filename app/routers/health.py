# routers/health.py
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "ok", "message": "FastAPI + Postgres demo works!"}
