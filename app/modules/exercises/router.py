from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.modules.exercises.schemas import ExerciseCreate, ExerciseUpdate, ExerciseResponse
from app.modules.exercises import service

router = APIRouter(prefix="/exercises", tags=["Exercises"])


@router.get("/", response_model=list[ExerciseResponse])
def list_exercises(db: Session = Depends(get_db)):
    """GET /exercises — list all exercises. Any logged-in user can see."""
    return service.get_exercises(db=db)


@router.get("/{exercise_id}", response_model=ExerciseResponse)
def get_exercise(exercise_id: int, db: Session = Depends(get_db)):
    """GET /exercises/{id} — get one exercise by ID."""
    return service.get_exercise(db=db, exercise_id=exercise_id)


@router.post("/", response_model=ExerciseResponse)
def create_exercise(
    data: ExerciseCreate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    """POST /exercises — create a new exercise. Must be logged in."""
    return service.create_exercise(db=db, data=data)


@router.put("/{exercise_id}", response_model=ExerciseResponse)
def update_exercise(
    exercise_id: int,
    data: ExerciseUpdate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    """PUT /exercises/{id} — update an exercise. Must be logged in."""
    return service.update_exercise(db=db, exercise_id=exercise_id, data=data)


@router.delete("/{exercise_id}")
def delete_exercise(
    exercise_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    """DELETE /exercises/{id} — delete an exercise. Must be logged in."""
    service.delete_exercise(db=db, exercise_id=exercise_id)
    return {"message": "Exercise deleted"}