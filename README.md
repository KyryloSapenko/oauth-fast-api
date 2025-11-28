# FastAPI + PostgreSQL + Gmail Integration

Research project exploring FastAPI with PostgreSQL database and Gmail email sending via Google OAuth2.

## Features

- **FastAPI** - Modern async Python web framework
- **PostgreSQL** - Async database operations with SQLAlchemy
- **Gmail API** - Send emails using Google OAuth2 authentication
- **OAuth2 Flow** - Secure Google account authorization
- **Clean Architecture** - Separated routers, services, and models

## Tech Stack

- Python 3.11+
- FastAPI
- SQLAlchemy (async)
- PostgreSQL
- Google OAuth2
- Gmail API

## Installation

```bash
pip install "fastapi[standard]" "sqlalchemy[asyncio]" psycopg[binary] google-auth-oauthlib google-api-python-client python-dotenv
```

## Setup

1. Create `.env` file:
```env
DB_USER=your_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database
```

2. Setup Google OAuth2:
   - Create project in [Google Cloud Console](https://console.cloud.google.com/)
   - Enable Gmail API
   - Create OAuth 2.0 credentials
   - Download as `client_secret.json` to project root
   - Add `http://localhost:8000/auth/google/callback` to authorized redirect URIs

## Run

```bash
uvicorn main:app --reload
```

## API Endpoints

### Authentication
- `GET /auth/google` - Start Google OAuth2 flow
- `GET /auth/google/callback` - OAuth2 callback handler

### Gmail
- `GET /gmail/send-email` - Send email via Gmail API
  - Query params: `auth_id`, `to`, `subject`, `body`

### Health
- `GET /` - Health check

## Project Structure

```
app/
├── config.py          # Configuration
├── db.py              # Database setup
├── models/            # SQLAlchemy models
├── schemas.py         # Pydantic schemas
├── services/          # Business logic
│   ├── auth_service.py
│   └── gmail_service.py
└── routers/           # API endpoints
    ├── auth.py
    ├── gmail.py
    └── health.py
```

## Usage Flow

1. Navigate to `/auth/google` to authenticate with Google
2. Complete OAuth2 flow and receive `auth_id`
3. Use `auth_id` to send emails via `/gmail/send-email`

## Notes

This is a research project to explore integration between FastAPI, PostgreSQL, and Gmail API using OAuth2 authentication.
