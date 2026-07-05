from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.exercise import ExerciseRead
from app.services.exercise_service import list_exercises

router = APIRouter(prefix="/exercises", tags=["Exercises"])


@router.get("/", response_model=list[ExerciseRead], summary="List exercises")
async def get_exercises(
    category: str | None = Query(default=None),
    muscle_group: str | None = Query(default=None),
    search: str | None = Query(default=None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await list_exercises(db, category, muscle_group, search)
