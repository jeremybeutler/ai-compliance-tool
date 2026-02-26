from sqlalchemy import String, Text, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship, Mapped, mapped_column
from uuid import UUID

from app.models.base import Base, UUIDPrimaryKeyMixin


class Requirement(Base, UUIDPrimaryKeyMixin):
    __tablename__ = "requirements"
    __table_args__ = (
        UniqueConstraint(
            "framework_id",
            "control_id",
            name="uq_requirement_framework_control",
        ),
    )

    framework_id: Mapped[UUID] = mapped_column(
        ForeignKey("frameworks.id"),
        nullable=False,
    )
    framework = relationship("Framework", back_populates="requirements")

    control_id: Mapped[str] = mapped_column(String(50), nullable=False)
    title: Mapped[str] = mapped_column(Text, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)

    evidence_links = relationship(
        "RequirementEvidence",
        back_populates="requirement",
        cascade="all, delete-orphan",
    )