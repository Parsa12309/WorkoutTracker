from pydantic import BaseModel, ConfigDict


class MessageResponse(BaseModel):
    message: str


class PaginatedResponseMeta(BaseModel):
    total: int
    page: int
    page_size: int


class HealthResponse(BaseModel):
    status: str


class BaseSchema(BaseModel):
    pass


class ORMBase(BaseSchema):
    model_config = ConfigDict(from_attributes=True)
