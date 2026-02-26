from uuid import UUID
from datetime import datetime
from pydantic import BaseModel
from app.schemas.common import ORMBase


class EvidenceBase(BaseModel):
    title: str
    description: str | None = None
    evidence_type: str
    source: str | None = None
    owner: str | None = None
    expires_at: datetime | None = None


class EvidenceCreate(EvidenceBase):
    pass


class EvidenceRead(EvidenceBase, ORMBase):
    id: UUID
    collected_at: datetime


class EvidenceRequirementLink(BaseModel):
    requirement_id: UUID
    control_id: str
    title: str
    coverage_note: str | None = None
    confidence: int | None = None


class EvidenceWithRequirements(EvidenceRead):
    requirements: list[EvidenceRequirementLink]