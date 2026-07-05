from sqlalchemy import Float, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class WorkoutItem(Base):
    __tablename__ = "workout_items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    workout_id: Mapped[int] = mapped_column(
        ForeignKey("workouts.id", ondelete="CASCADE"), nullable=False, index=True
    )
    exercise_id: Mapped[int] = mapped_column(
        ForeignKey("exercises.id", ondelete="RESTRICT"), nullable=False, index=True
    )

    planned_sets: Mapped[int] = mapped_column(Integer, nullable=False)
    planned_reps: Mapped[int] = mapped_column(Integer, nullable=False)
    planned_weight: Mapped[float | None] = mapped_column(Float, nullable=True)
    planned_duration_minutes: Mapped[int | None] = mapped_column(Integer, nullable=True)
    planned_distance_km: Mapped[float | None] = mapped_column(Float, nullable=True)
    rest_seconds: Mapped[int | None] = mapped_column(Integer, nullable=True)

    completed_sets: Mapped[int | None] = mapped_column(Integer, nullable=True)
    completed_reps: Mapped[int | None] = mapped_column(Integer, nullable=True)
    completed_weight: Mapped[float | None] = mapped_column(Float, nullable=True)
    completed_duration_minutes: Mapped[int | None] = mapped_column(
        Integer, nullable=True
    )
    completed_distance_km: Mapped[float | None] = mapped_column(Float, nullable=True)
    comments: Mapped[str | None] = mapped_column(Text, nullable=True)

    workout = relationship("Workout", back_populates="items")
    exercise = relationship("Exercise", back_populates="workout_items")
