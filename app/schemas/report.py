from pydantic import BaseModel


class WorkoutSummaryReport(BaseModel):
    total_completed_workouts: int
    total_pending_workouts: int
    total_workouts: int
    total_exercise_items: int


class ExerciseProgressItem(BaseModel):
    exercise_name: str
    total_sessions: int
    max_completed_weight: float | None
    total_completed_volume: float
