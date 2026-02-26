from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDPrimaryKeyMixin


class Framework(Base, UUIDPrimaryKeyMixin):
    __tablename__ = "frameworks"

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    version: Mapped[str | None] = mapped_column(String(50))
    description: Mapped[str | None] = mapped_column(Text)

    requirements = relationship(
        "Requirement",
        back_populates=None,
        cascade="all, delete-orphan",
    )