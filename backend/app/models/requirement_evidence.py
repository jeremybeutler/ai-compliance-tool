from sqlalchemy import ForeignKey, Text, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from uuid import UUID

from app.models.base import Base


class RequirementEvidence(Base):
    __tablename__ = "requirement_evidence"

    requirement_id: Mapped[UUID] = mapped_column(
        ForeignKey("requirements.id"),
        primary_key=True,
    )
    evidence_id: Mapped[UUID] = mapped_column(
        ForeignKey("evidence.id"),
        primary_key=True,
    )

    coverage_note: Mapped[str | None] = mapped_column(Text)
    confidence: Mapped[int | None] = mapped_column(Integer)  # 1–5

    requirement = relationship(
        "Requirement",
        back_populates="evidence_links",
    )
    evidence = relationship(
        "Evidence",
        back_populates="requirement_links",
    )