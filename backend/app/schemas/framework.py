from uuid import UUID
from pydantic import BaseModel, Field
from app.schemas.requirement import RequirementBase


class FrameworkBase(BaseModel):
    id: UUID
    name: str
    version: str
    description: str | None = None

    class Config:
        from_attributes = True


class FrameworkRead(FrameworkBase):
    requirements: list[RequirementBase] = Field(default_factory=list)

    class Config:
        from_attributes = True