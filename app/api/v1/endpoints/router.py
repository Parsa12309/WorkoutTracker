from fastapi import APIRouter

from app.api.v1.endpoints import auth, exercises, health, reports, users, workouts

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(exercises.router)
api_router.include_router(workouts.router)
api_router.include_router(reports.router)
