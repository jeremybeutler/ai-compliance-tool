from uuid import UUID
from pydantic import BaseModel
from app.schemas.requirement_evidence import RequirementEvidenceLink

class FrameworkSummary(BaseModel):
    id: UUID
    name: str
    version: str

    class Config:
        from_attributes = True


class RequirementBase(BaseModel):
    id: UUID
    control_id: str
    title: str
    description: str

    class Config:
        from_attributes = True


class RequirementRead(RequirementBase):
    framework: FrameworkSummary

    class Config:
        from_attributes = True


class RequirementCreate(BaseModel):
    control_id: str
    title: str
    description: str
    framework_id: UUID