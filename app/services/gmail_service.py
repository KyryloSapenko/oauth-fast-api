# services/gmail_service.py
import base64
from email.message import EmailMessage

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

from ..models import GmailAuth
from ..config import SCOPES


class GmailService:
    @staticmethod
    def get_gmail_service(gmail_auth: GmailAuth):
        """Build Gmail API service with stored credentials."""
        creds = Credentials(
            token=None,
            refresh_token=gmail_auth.refresh_token,
            token_uri=gmail_auth.token_uri,
            client_id=gmail_auth.client_id,
            client_secret=gmail_auth.client_secret,
            scopes=SCOPES,
        )
        return build("gmail", "v1", credentials=creds)

    @staticmethod
    def build_message(to: str, subject: str, body: str) -> dict:
        """Build email message in Gmail API format."""
        msg = EmailMessage()
        msg["To"] = to
        msg["Subject"] = subject
        msg.set_content(body)

        raw = base64.urlsafe_b64encode(msg.as_bytes()).decode("utf-8")
        return {"raw": raw}

    @staticmethod
    def send_email(service, to: str, subject: str, body: str) -> dict:
        """Send email using Gmail API."""
        message = GmailService.build_message(to, subject, body)
        result = service.users().messages().send(userId="me", body=message).execute()
        return result
