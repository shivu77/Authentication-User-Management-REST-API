# Authentication & User Management REST API (FastAPI + SQLite + JWT)

![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688?logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-Auth-black?logo=jsonwebtokens&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-Ready-2088FF?logo=githubactions&logoColor=white)
![PyTest](https://img.shields.io/badge/PyTest-Tests-0A9EDC?logo=pytest&logoColor=white)

## Overview
- Secure signup and login system with JWT-based authentication.
- Password hashing using bcrypt via Passlib.
- Profile management endpoints for reading and updating user data.
- Modular, production-style backend following clean architecture.
- Built for real-world usage and easy integration with web/mobile frontends.

## Features
- User Registration
- Login with JWT
- Token verification endpoint
- Protected profile routes
- SQLite database + SQLAlchemy ORM
- Logging + Global error handling
- Full test suite
- Docker-ready
- CI/CD-ready

## Project Structure
```
auth_api/
 ┣ app/
 ┃ ┣ config/
 ┃ ┣ models/
 ┃ ┣ schemas/
 ┃ ┣ routes/
 ┃ ┣ utils/
 ┃ ┣ exceptions/
 ┃ ┣ core/
 ┃ ┗ main.py
 ┣ tests/
 ┣ .gitignore
 ┣ README.md
 ┣ requirements.txt
 ┗ .env.example
```

## Setup Instructions
1. Clone & Install
```
git clone <repo-url>
cd auth_api
pip install -r requirements.txt
```

2. Create .env File  
Use the template from `.env.example`.

3. Initialize Database
```
python -c "from app.config.database import init_db; init_db()"
```

4. Run Server
```
uvicorn app.main:app --reload
```

## Testing
```
pytest -vv
```

## Docker Instructions
Build:
```
docker build -t auth-api .
```
Run:
```
docker run -p 8000:8000 auth-api
```

## Deployment
- Run with Docker:
```
docker build -t auth-api .
docker run -p 8000:8000 auth-api
```
- Run with Docker Compose:
```
docker-compose up --build
```
- Note: SQLite is file-based; no separate DB container is required. For Docker Compose, set `DB_URL=sqlite:////data/auth.db` in `.env` to store the database in the mounted `/data` volume.

## CI/CD Overview
- Automatic tests on every push and pull request via GitHub Actions.
- Automated Docker image builds after tests succeed.
- Production-ready pipeline suitable for deployment workflows.

## Advanced Authentication
- Refresh Token system with rotation and revocation.
- Role-Based Access Control (RBAC) with `user` and `admin` roles.
- Admin-only endpoint: `GET /auth/admin/users`.
- Optional API rate limiting middleware to prevent bursts.
- OAuth2 provider hooks (Google, GitHub) for future integration.

### Refresh Tokens
- Issue and rotate refresh tokens with longer expiry (default 7 days).
- Store refresh tokens in the `refresh_tokens` table with `revoked` flag.
- Logout revokes a refresh token.
- To create new tables (including `refresh_tokens`), run:
```
python -c "from app.config.database import init_db; init_db()"
```

## API Endpoints
- POST `/auth/signup`
```
{
  "email": "user@example.com",
  "username": "testuser",
  "password": "strongpassword"
}
```
- POST `/auth/login`
```
{
  "email": "user@example.com",
  "password": "strongpassword"
}
```
- GET `/auth/verify-token`  
Headers:
```
Authorization: Bearer <token>
```
- GET `/auth/profile` (Protected)  
- PUT `/auth/profile` (Protected)

## Architecture Diagram
```mermaid
flowchart TD
  A[Client] --> B[FastAPI Router]
  B --> C[Schemas & Validation]
  C --> D[Auth Utilities - JWT & Hashing]
  D --> E[SQLite Database]
  B --> F[Logging & Error Handlers]
```

## System Flow Diagram
```mermaid
sequenceDiagram
  User ->> API: /auth/signup or /auth/login
  API ->> AuthUtils: Hash / Verify Password
  API ->> AuthUtils: Generate JWT
  User ->> API: Request /auth/profile with token
  API ->> AuthUtils: Validate token
  API ->> DB: Fetch user data
  API ->> User: Return profile
```

## Contribution Guidelines
See `CONTRIBUTING.md` for branch naming, commit message format, and PR workflow.

## License
Licensed under the MIT License. See `LICENSE` for details.

## Recommended Repo Tags
`fastapi`, `authentication`, `jwt`, `sqlite`, `python-api`, `user-management`, `backend-service`, `secure-auth`, `rest-api`
