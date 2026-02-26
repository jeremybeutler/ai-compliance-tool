from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class ReviewCreate(BaseModel):
    requirement_id: UUID
    status: str
    rationale: Optional[str] = None
    reviewer: Optional[str] = None

class ReviewOut(ReviewCreate):
    id: UUID
    reviewed_at: datetime

    class Config:
        orm_mode = True

