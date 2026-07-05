from datetime import datetime

from app.schemas.common import ORMBase


class ExerciseRead(ORMBase):
    id: int
    name: str
    description: str
    category: str
    muscle_group: str
    created_at: datetime
