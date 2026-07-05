from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.exercise import Exercise
from app.models.user import User
from app.models.workout import Workout
from app.models.workout_item import WorkoutItem
from app.schemas.workout import (
    WorkoutComplete,
    WorkoutCreate,
    WorkoutUpdate,
)
from app.utils.pagination import get_offset


async def get_workout_by_id(
    db: AsyncSession,
    user_id: int,
    workout_id: int,
) -> Workout:
    stmt = (
        select(Workout)
        .where(
            Workout.id == workout_id,
            Workout.user_id == user_id,
        )
        .options(selectinload(Workout.items))
    )

    result = await db.execute(stmt)
    workout = result.scalar_one_or_none()

    if not workout:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout not found",
        )

    return workout


async def create_workout(
    db: AsyncSession,
    user: User,
    payload: WorkoutCreate,
) -> Workout:

    if not payload.items:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Workout must have at least one item",
        )

    workout = Workout(
        user_id=user.id,
        title=payload.title,
        notes=payload.notes,
        scheduled_at=payload.scheduled_at,
        status="pending",
    )

    db.add(workout)

    # برای گرفتن workout.id
    await db.flush()

    for item in payload.items:
        exercise = await db.get(Exercise, item.exercise_id)

        if not exercise:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Exercise {item.exercise_id} not found",
            )

        db.add(
            WorkoutItem(
                workout_id=workout.id,
                exercise_id=item.exercise_id,
                planned_sets=item.planned_sets,
                planned_reps=item.planned_reps,
                planned_weight=item.planned_weight,
                planned_duration_minutes=item.planned_duration_minutes,
                planned_distance_km=item.planned_distance_km,
                rest_seconds=item.rest_seconds,
            )
        )

    await db.commit()

    return await get_workout_by_id(
        db,
        user.id,
        workout.id,
    )


async def list_workouts(
    db: AsyncSession,
    user: User,
    page: int = 1,
    page_size: int = 10,
    status_filter: str | None = None,
) -> tuple[list[Workout], int]:

    stmt = (
        select(Workout)
        .where(Workout.user_id == user.id)
        .options(selectinload(Workout.items))
        .order_by(Workout.scheduled_at.asc())
    )

    count_stmt = (
        select(func.count()).select_from(Workout).where(Workout.user_id == user.id)
    )

    if status_filter:
        stmt = stmt.where(Workout.status == status_filter)
        count_stmt = count_stmt.where(Workout.status == status_filter)

    stmt = stmt.offset(get_offset(page, page_size)).limit(page_size)

    result = await db.execute(stmt)
    workouts = list(result.scalars().all())

    total_result = await db.execute(count_stmt)
    total = int(total_result.scalar_one())

    return workouts, total


async def update_workout(
    db: AsyncSession,
    user: User,
    workout_id: int,
    payload: WorkoutUpdate,
) -> Workout:

    workout = await get_workout_by_id(
        db,
        user.id,
        workout_id,
    )

    update_data = payload.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(workout, field, value)

    await db.commit()

    return await get_workout_by_id(
        db,
        user.id,
        workout.id,
    )


async def delete_workout(
    db: AsyncSession,
    user: User,
    workout_id: int,
) -> None:

    workout = await get_workout_by_id(
        db,
        user.id,
        workout_id,
    )

    await db.delete(workout)
    await db.commit()


async def complete_workout(
    db: AsyncSession,
    user: User,
    workout_id: int,
    payload: WorkoutComplete,
) -> Workout:

    workout = await get_workout_by_id(
        db,
        user.id,
        workout_id,
    )

    item_map = {item.id: item for item in workout.items}

    for item_payload in payload.items:

        item = item_map.get(item_payload.item_id)

        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Workout item {item_payload.item_id} not found",
            )

        item.completed_sets = item_payload.completed_sets
        item.completed_reps = item_payload.completed_reps
        item.completed_weight = item_payload.completed_weight
        item.completed_duration_minutes = item_payload.completed_duration_minutes
        item.completed_distance_km = item_payload.completed_distance_km
        item.comments = item_payload.comments

    if payload.notes is not None:
        workout.notes = payload.notes

    workout.status = "completed"
    workout.completed_at = datetime.now(timezone.utc)

    await db.commit()

    return await get_workout_by_id(
        db,
        user.id,
        workout.id,
    )
