from datetime import datetime, timezone
from sqlalchemy import Boolean, DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from fastapi_class1.db import Base


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    priority: Mapped[str] = mapped_column(String(16), nullable=False, default="medium")
    done: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )


### CREATE TABLE tasks IF NOT EXISTS (
###     id INTEGER PRIMARY KEY AUTOINCREMENT,
###     title VARCHAR(120) NOT NULL,
###     description TEXT,
###     priority VARCHAR(16) NOT NULL DEFAULT 'medium',
###     done BOOLEAN NOT NULL DEFAULT 0,
###     created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
### );
