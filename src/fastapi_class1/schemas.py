from datetime import datetime
from typing import Literal
from pydantic import (
    BaseModel, ConfigDict, Field,
    computed_field, field_validator,
)

Priority = Literal["low", "medium", "high"]


class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=1000)
    priority: Priority = "medium"

    @field_validator("title")
    @classmethod
    def normalize_title(cls, v: str) -> str:
        cleaned = " ".join(v.split())
        if not cleaned:
            raise ValueError("Title cannot be blank")
        return cleaned


class TaskCreate(TaskBase):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=1000)
    priority: Priority | None = None
    done: bool | None = None


class TaskPatch(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=1000)
    priority: Priority | None = None
    done: bool | None = None


class TaskRead(TaskBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    done: bool
    created_at: datetime

    @computed_field
    @property
    def is_high_priority_open(self) -> bool:
        return self.priority == "high" and not self.done