from pydantic import BaseModel
from datetime import datetime


class ExerciseCreate(BaseModel):
    name: str
    category: str
    description: str | None = None


class ExerciseUpdate(BaseModel):
    name: str | None = None
    category: str | None = None
    description: str | None = None


class ExerciseResponse(BaseModel):
    id: int
    name: str
    category: str
    description: str | None = None
    created_at: datetime

    class Config:
        from_attributes = True