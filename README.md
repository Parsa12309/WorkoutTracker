# Workout Tracker API
Production-style backend API for a workout tracker application built
with FastAPI.
## Features
- User signup, login, logout
- JWT access and refresh authentication
- Refresh token rotation
- Exercise seed data
- Workout CRUD
- Schedule workouts
- Complete workouts and track progress
- Reports and analytics
- Async SQLAlchemy
- PostgreSQL
- Alembic migrations
- Dockerized setup
- Pytest test suite
- Swagger / OpenAPI docs
## Tech Stack
- Python 3.12
- FastAPI
- SQLAlchemy 2.x Async
- PostgreSQL
- Alembic
- Pydantic v2
- JWT
- Docker
- Pytest
- Ruff / Black
## Quick Start
### 1. Create env
```bash
cp .env.example .env
2. Run with Docker
docker compose up --build
3. Open API docs
• Swagger UI: http://localhost:8000/docs
• ReDoc: http://localhost:8000/redoc
Local Setup
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
alembic upgrade head
python -m app.db.seed
uvicorn app.main:app --reload
Testing
pytest
Useful Make commands
make run
make lint
make format
make test
make migrate
make seed
make docker-up
API Endpoints
Health
• GET /api/v1/health
Auth
• POST /api/v1/auth/signup
• POST /api/v1/auth/login
• POST /api/v1/auth/refresh
• POST /api/v1/auth/logout
• GET /api/v1/auth/me
Users
• GET /api/v1/users/me
Exercises
• GET /api/v1/exercises
o query params:
▪ category
▪ muscle_group
▪ search
Workouts
• POST /api/v1/workouts
• GET /api/v1/workouts?page=1&page_size=10&status=pending
• GET /api/v1/workouts/{id}
• PATCH /api/v1/workouts/{id}
• POST /api/v1/workouts/{id}/complete
• DELETE /api/v1/workouts/{id}
Reports
• GET /api/v1/reports/summary
• GET /api/v1/reports/progress
Notes
• Users only access their own workouts.
• Dates should be ISO 8601.
• Use UTC-aware timestamps.
• Refresh tokens are revoked on logout and rotated on refresh.
```