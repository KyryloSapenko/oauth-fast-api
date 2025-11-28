# routers/__init__.py
from .auth import router as auth_router
from .gmail import router as gmail_router
from .health import router as health_router

__all__ = ["auth_router", "gmail_router", "health_router"]
