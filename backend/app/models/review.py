from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import Base
import uuid
from sqlalchemy.dialects.postgresql import UUID

class Review(Base):
    __tablename__ = "reviews"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    requirement_id = Column(
        UUID(as_uuid=True),
        ForeignKey("requirements.id"),
        nullable=False
    )

    status = Column(String, nullable=False)
    # e.g. "PASS", "FAIL", "PARTIAL", "NOT_APPLICABLE"

    rationale = Column(Text)
    reviewer = Column(String)
    reviewed_at = Column(DateTime, default=datetime.utcnow)

    requirement = relationship("Requirement", backref="reviews")

