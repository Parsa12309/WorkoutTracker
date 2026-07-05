from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.common import MessageResponse, PaginatedResponseMeta

from app.schemas.workout import (
    WorkoutComplete,
    WorkoutCreate,
    WorkoutListResponse,
    WorkoutRead,
    WorkoutUpdate,
)
from app.services.workout_service import (
    complete_workout,
    create_workout,
    delete_workout,
    get_workout_by_id,
    list_workouts,
    update_workout,
)

router = APIRouter(prefix="/workouts", tags=["Workouts"])


@router.post("/", response_model=WorkoutRead, status_code=status.HTTP_201_CREATED)
async def create_workout_endpoint(
    payload: WorkoutCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_workout(db, current_user, payload)


@router.get("/", response_model=WorkoutListResponse)
async def list_workouts_endpoint(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    status_filter: str | None = Query(default=None, alias="status"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    items, total = await list_workouts(db, current_user, page, page_size, status_filter)

    return WorkoutListResponse(
        items=items,
        meta=PaginatedResponseMeta(total=total, page=page, page_size=page_size),
    )


@router.get("/{workout_id}", response_model=WorkoutRead)
async def get_workout_endpoint(
    workout_id: int,
    db: AsyncSession = Depends(get_db),
    current_uesr: User = Depends(get_current_user),
):
    return await get_workout_by_id(db, current_uesr.id, workout_id)


@router.patch("/{workou_id}", response_model=WorkoutRead)
async def updat_workout_endpoint(
    workout_id: int,
    payload: WorkoutUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await update_workout(db, current_user, workout_id, payload)


@router.post("/{workout_id}/complete", response_model=WorkoutRead)
async def complete_workou_endpoint(
    workout_id: int,
    payload: WorkoutComplete,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await complete_workout(db, current_user, workout_id, payload)


@router.delete("/{workout_id}", response_model=MessageResponse)
async def delete_workout_endpoint(
    workout_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await delete_workout(db, current_user, workout_id)
    return MessageResponse(message="Workout deleted successfully")
