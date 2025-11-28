# routers/auth.py
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession

from ..db import get_db
from ..services import AuthService

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.get("/google")
def auth_google():
    """Initiate Google OAuth2 authentication flow."""
    flow = AuthService.build_flow()
    auth_url, _ = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
        prompt="consent",
    )
    return RedirectResponse(auth_url)


@router.get("/google/callback")
async def auth_google_callback(
    request: Request,
    db: AsyncSession = Depends(get_db)
):
    """Handle Google OAuth2 callback and save credentials."""
    code = request.query_params.get("code")
    if not code:
        raise HTTPException(status_code=400, detail="Missing authorization code")

    flow = AuthService.build_flow()
    flow.fetch_token(code=code)
    creds = flow.credentials

    user = await AuthService.get_or_create_gmail_auth(db, creds)

    if not user:
        raise HTTPException(status_code=500, detail="Failed to save Gmail credentials")

    return {
        "status": "ok",
        "message": "Gmail connected successfully",
        "auth_id": user.id
    }
