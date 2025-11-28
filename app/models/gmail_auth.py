# models/gmail_auth.py
from sqlalchemy import Column, Integer, String, Text
from ..db import Base


class GmailAuth(Base):
    __tablename__ = "gmail_auth"

    id = Column(Integer, primary_key=True, index=True)
    refresh_token = Column(Text, nullable=False)
    token_uri = Column(String(200), nullable=False)
    client_id = Column(String(200), nullable=False)
    client_secret = Column(String(200), nullable=False)
