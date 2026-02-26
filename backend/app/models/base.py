from datetime import datetime
from uuid import uuid4, UUID

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import DateTime


class Base(DeclarativeBase):
    """
    Base class for all SQLAlchemy ORM models.
    """

    # Optional: shared audit fields (comment out if not wanted yet)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        nullable=False,
    )

    updated_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        onupdate=datetime.utcnow,
    )


class UUIDPrimaryKeyMixin:
    """
    Mixin for UUID primary keys.
    Use this if you want consistent UUID IDs across models.
    """
    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4,
    )