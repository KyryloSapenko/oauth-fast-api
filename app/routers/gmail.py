# routers/gmail.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from ..db import get_db
from ..services import AuthService, GmailService

router = APIRouter(prefix="/gmail", tags=["gmail"])


@router.get("/send-email")
async def send_email(
    auth_id: int,
    to: str,
    subject: str,
    body: str,
    db: AsyncSession = Depends(get_db)
):
    """Send email using stored Gmail credentials."""
    gmail_auth = await AuthService.get_gmail_auth(db, auth_id)
    if not gmail_auth:
        raise HTTPException(
            status_code=404,
            detail="Gmail credentials not found. Please authenticate first."
        )

    service = GmailService.get_gmail_service(gmail_auth)
    result = GmailService.send_email(service, to, subject, body)

    return {
        "status": "sent",
        "gmail_message_id": result.get("id"),
        "to": to,
        "subject": subject
    }
