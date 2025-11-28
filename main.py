# main.py
from fastapi import FastAPI

from app.db import Base, engine
from app.routers import auth_router, gmail_router, health_router

app = FastAPI(
    title="FastAPI + Postgres + Gmail Demo",
    description="API for managing items and sending emails via Gmail",
    version="1.0.0"
)


# ------------ Database Initialization ------------

@app.on_event("startup")
async def on_startup():
    """Create all database tables on startup."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


# ------------ Include Routers ------------

app.include_router(health_router)
app.include_router(auth_router)
app.include_router(gmail_router)
