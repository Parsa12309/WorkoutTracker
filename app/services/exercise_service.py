from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.exercise import Exercise


async def list_exercises(
    db: AsyncSession,
    category: str | None = None,
    muscle_group: str | None = None,
    search: str | None = None,
) -> list[Exercise]:
    stmt = select(Exercise).order_by(Exercise.name.asc())

    if category:
        stmt = stmt.where(Exercise.category.ilike(f"%{category}%"))
    if muscle_group:
        stmt = stmt.where(Exercise.muscle_group.ilike(f"%{muscle_group}%"))
    if search:
        stmt = stmt.where(
            (Exercise.name.ilike(f"%{search}%"))
            | (Exercise.description.ilike(f"%{search}%"))
        )
    result = await db.execute(stmt)
    return list(result.scalars().all())


async def count_exercises(db: AsyncSession) -> int:
    result = await db.execute(select(func.count()).select_from(Exercise))
    return int(result.scalar_one())
