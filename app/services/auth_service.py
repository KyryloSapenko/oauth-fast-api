# services/auth_service.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException
from google_auth_oauthlib.flow import Flow

from ..models import GmailAuth
from ..config import CLIENT_SECRETS_FILE, SCOPES, REDIRECT_URI


class AuthService:
    @staticmethod
    def build_flow() -> Flow:
        """Create OAuth2 flow for Google authentication."""
        return Flow.from_client_secrets_file(
            CLIENT_SECRETS_FILE,
            scopes=SCOPES,
            redirect_uri=REDIRECT_URI,
        )

    @staticmethod
    async def get_or_create_gmail_auth(db: AsyncSession, creds) -> GmailAuth:
        """Get existing or create new Gmail authentication record."""
        if not creds.refresh_token:
            raise HTTPException(
                status_code=400,
                detail="No refresh token received. Try re-authenticating."
            )

        result = await db.execute(
            select(GmailAuth).where(GmailAuth.refresh_token == creds.refresh_token)
        )
        gmail_auth = result.scalar_one_or_none()

        if gmail_auth is None:
            gmail_auth = GmailAuth(
                refresh_token=creds.refresh_token,
                token_uri=creds.token_uri,
                client_id=creds.client_id,
                client_secret=creds.client_secret,
            )
            db.add(gmail_auth)
            await db.commit()
            await db.refresh(gmail_auth)

        return gmail_auth

    @staticmethod
    async def get_gmail_auth(db: AsyncSession, auth_id: int) -> GmailAuth | None:
        """Get Gmail authentication record by ID."""
        result = await db.execute(select(GmailAuth).where(GmailAuth.id == auth_id))
        return result.scalar_one_or_none()
