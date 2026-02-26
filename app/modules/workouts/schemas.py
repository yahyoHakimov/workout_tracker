from pydantic import BaseModel
from datetime import date, datetime


class WorkoutExerciseCreate(BaseModel):
    exercise_id: int
    sets: int = 3
    reps: int = 10
    weight: float | None = None


class WorkoutExerciseResponse(BaseModel):
    id: int
    exercise_id: int
    exercise_name: str
    sets: int
    reps: int
    weight: float | None = None
    is_completed: bool

    class Config:
        from_attributes = True


class WorkoutExerciseUpdate(BaseModel):
    sets: int | None = None
    reps: int | None = None
    weight: float | None = None
    is_completed: bool | None = None


class WorkoutCreate(BaseModel):
    title: str
    scheduled_date: date
    notes: str | None = None
    exercises: list[WorkoutExerciseCreate]


class WorkoutUpdate(BaseModel):
    title: str | None = None
    scheduled_date: date | None = None
    notes: str | None = None


class WorkoutResponse(BaseModel):
    id: int
    title: str
    scheduled_date: date
    status: str
    notes: str | None = None
    exercises: list[WorkoutExerciseResponse]
    created_at: datetime

    class Config:
        from_attributes = True