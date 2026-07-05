from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from app.schemas.common import ORMBase, PaginatedResponseMeta


class WorkoutItemCreate(BaseModel):
    exercise_id: int
    planned_sets: int = Field(ge=1)
    planned_reps: int = Field(ge=1)
    planned_weight: Optional[float] = Field(default=None, ge=0)
    planned_duration_minutes: Optional[int] = Field(default=None, ge=0)
    planned_distance_km: Optional[float] = Field(default=None, ge=0)
    rest_seconds: Optional[int] = Field(default=None, ge=0)


class WorkoutCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    notes: Optional[str] = None
    scheduled_at: datetime
    items: list[WorkoutItemCreate]


class WorkoutUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=255)
    notes: Optional[str] = None
    status: Optional[str] = None
    scheduled_at: Optional[datetime] = None


class WorkoutItemComplete(BaseModel):
    item_id: int
    completed_sets: Optional[int] = Field(default=None, ge=0)
    completed_reps: Optional[int] = Field(default=None, ge=0)
    completed_weight: Optional[float] = Field(default=None, ge=0)
    completed_duration_minutes: Optional[int] = Field(default=None, ge=0)
    completed_distance_km: Optional[float] = Field(default=None, ge=0)
    comments: Optional[str] = None


class WorkoutComplete(BaseModel):
    notes: Optional[str] = None
    items: list[WorkoutItemComplete]


class WorkoutItemRead(ORMBase):
    id: int
    exercise_id: int
    planned_sets: int
    planned_reps: int
    planned_weight: Optional[float]
    planned_duration_minutes: Optional[int]
    planned_distance_km: Optional[float]
    rest_seconds: Optional[int]
    completed_sets: Optional[int]
    completed_reps: Optional[int]
    completed_weight: Optional[float]
    completed_duration_minutes: Optional[int]
    completed_distance_km: Optional[float]
    comments: Optional[str]


class WorkoutRead(ORMBase):
    id: int
    user_id: int
    title: str
    notes: Optional[str]
    status: str
    scheduled_at: datetime
    completed_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    items: list[WorkoutItemRead]


class WorkoutListResponse(BaseModel):
    items: list[WorkoutRead]
    meta: PaginatedResponseMeta
