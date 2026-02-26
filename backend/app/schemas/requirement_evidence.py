from uuid import UUID
from pydantic import BaseModel

class RequirementEvidenceLink(BaseModel):
    requirement_id: UUID
    evidence_id: UUID

    class Config:
        from_attributes = True