from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.exercise import Exercise
from app.models.user import User
from app.models.workout import Workout
from app.models.workout_item import WorkoutItem
from app.schemas.report import ExerciseProgressItem, WorkoutSummaryReport


async def get_summary_report(db: AsyncSession, user: User) -> WorkoutSummaryReport:
    total_workouts_result = await db.execute(
        select(func.count()).select_from(Workout).where(Workout.user_id == user.id)
    )
    total_workouts = int(total_workouts_result.scalar_one())

    completed_result = await db.execute(
        select(func.count())
        .select_from(Workout)
        .where(Workout.user_id == user.id, Workout.status == "completed")
    )
    completed = int(completed_result.scalar_one())

    pending_result = await db.execute(
        select(func.count())
        .select_from(Workout)
        .where(Workout.user_id == user.id, Workout.status == "pending")
    )
    pending = int(pending_result.scalar_one())

    items_rsult = await db.execute(
        select(func.count())
        .select_from(WorkoutItem)
        .join(Workout, Workout.id == WorkoutItem.workout_id)
        .where(Workout.user_id == user.id)
    )
    total_items = int(items_rsult.scalar_one())

    return WorkoutSummaryReport(
        total_completed_workouts=completed,
        total_pending_workouts=pending,
        total_workouts=total_workouts,
        total_exercise_items=total_items,
    )


async def get_exercise_progress(
    db: AsyncSession, user: User
) -> list[ExerciseProgressItem]:
    stmt = (
        select(
            Exercise.name,
            func.count(WorkoutItem.id),
            func.max(WorkoutItem.completed_weight),
            func.coalesce(
                func.sum(
                    func.coalesce(WorkoutItem.completed_weight, 0)
                    * func.coalesce(WorkoutItem.completed_reps, 0)
                    * func.coalesce(WorkoutItem.completed_sets, 0)
                ),
                0,
            ),
        )
        .join(WorkoutItem, WorkoutItem.exercise_id == Exercise.id)
        .join(Workout, Workout.id == WorkoutItem.workout_id)
        .where(Workout.user_id == user.id, Workout.status == "completed")
        .group_by(Exercise.name)
        .order_by(Exercise.name.asc())
    )

    result = await db.execute(stmt)
    rows = result.all()

    return [
        ExerciseProgressItem(
            exercise_name=row[0],
            total_sessions=int(row[1]),
            max_completed_weight=float(row[2]) if row[2] is not None else None,
            total_completed_volume=float(row[3] or 0),
        )
        for row in rows
    ]
