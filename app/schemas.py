# schemas.py
from pydantic import BaseModel

class GmailAuthBase(BaseModel):
    refresh_token: str
    token_uri: str
    client_id: str
    client_secret: str

class GmailAuthCreate(GmailAuthBase):
    pass

class GmailAuthRead(GmailAuthBase):
    id: int

    class Config:
        from_attributes = True  # Enable ORM mode