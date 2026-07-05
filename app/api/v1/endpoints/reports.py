from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.report import ExerciseProgressItem, WorkoutSummaryReport
from app.services.report_service import get_exercise_progress, get_summary_report

router = APIRouter(prefix="/reports", tags=["Reoptrs"])


@router.get(
    "/summary", response_model=WorkoutSummaryReport, summary="Workout summary report"
)
async def summary_report(
    db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)
):
    return await get_summary_report(db, current_user)


@router.get(
    "/progress",
    response_model=list[ExerciseProgressItem],
    summary="Exercise progress report",
)
async def exercise_pogress_report(
    db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)
):
    return await get_exercise_progress(db, current_user)
