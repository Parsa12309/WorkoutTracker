from datetime import datetime

from pydantic import EmailStr, Field

from app.schemas.common import ORMBase, BaseSchema


class UserCreate(BaseSchema):
    email: EmailStr
    full_name: str
    password: str = Field(min_length=6)


class UserRead(ORMBase):
    id: int
    email: EmailStr
    full_name: str
    is_active: bool
    created_at: datetime
