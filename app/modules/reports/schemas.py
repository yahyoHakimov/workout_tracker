from pydantic import BaseModel
from app.modules.workouts.schemas import WorkoutResponse


class SummaryResponse(BaseModel):
    total_workouts: int
    completed: int
    pending: int
    completion_rate: float


class HistoryResponse(BaseModel):
    period: str
    workouts: list[WorkoutResponse]
    total: int
    completed: int
    completion_rate: float