from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.modules.workouts.schemas import (
    WorkoutCreate, WorkoutUpdate,
    WorkoutExerciseUpdate, WorkoutResponse,
)
from app.modules.workouts import service

router = APIRouter(prefix="/workouts", tags=["Workouts"])


@router.post("/", response_model=WorkoutResponse)
def create_workout(
    data: WorkoutCreate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    return service.create_workout(db=db, user_id=user_id, data=data)


@router.get("/", response_model=list[WorkoutResponse])
def list_workouts(
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    return service.get_workouts(db=db, user_id=user_id)


@router.get("/{workout_id}", response_model=WorkoutResponse)
def get_workout(
    workout_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    return service.get_workout(db=db, user_id=user_id, workout_id=workout_id)


@router.put("/{workout_id}", response_model=WorkoutResponse)
def update_workout(
    workout_id: int,
    data: WorkoutUpdate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    return service.update_workout(db=db, user_id=user_id, workout_id=workout_id, data=data)


@router.put("/{workout_id}/exercises/{exercise_id}", response_model=WorkoutResponse)
def update_workout_exercise(
    workout_id: int,
    exercise_id: int,
    data: WorkoutExerciseUpdate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    return service.update_workout_exercise(
        db=db, user_id=user_id, workout_id=workout_id,
        exercise_id=exercise_id, data=data,
    )


@router.delete("/{workout_id}")
def delete_workout(
    workout_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    service.delete_workout(db=db, user_id=user_id, workout_id=workout_id)
    return {"message": "Workout deleted"}