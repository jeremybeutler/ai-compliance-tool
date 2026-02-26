from sqlalchemy import String, Text, DateTime
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import datetime

from app.models.base import Base, UUIDPrimaryKeyMixin


class Evidence(Base, UUIDPrimaryKeyMixin):
    __tablename__ = "evidence"

    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)

    evidence_type: Mapped[str] = mapped_column(String(50), nullable=False)
    source: Mapped[str | None] = mapped_column(String(100))

    owner: Mapped[str | None] = mapped_column(String(100))

    collected_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        nullable=False,
    )
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    requirement_links = relationship(
        "RequirementEvidence",
        back_populates="evidence",
        cascade="all, delete-orphan",
    )