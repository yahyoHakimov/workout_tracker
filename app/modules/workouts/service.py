from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import date

from app.modules.workouts.models import Workout, WorkoutExercise, WorkoutStatus
from app.modules.workouts.schemas import (
    WorkoutCreate, WorkoutUpdate,
    WorkoutExerciseUpdate, WorkoutExerciseResponse,
    WorkoutResponse,
)


def _build_response(workout: Workout) -> WorkoutResponse:
    
    exercises = []
    for we in workout.exercises:
        exercises.append(WorkoutExerciseResponse(
            id=we.id,
            exercise_id=we.exercise_id,
            exercise_name=we.exercise.name,  # ← relationship magic
            sets=we.sets,
            reps=we.reps,
            weight=we.weight,
            is_completed=we.is_completed,
        ))

    return WorkoutResponse(
        id=workout.id,
        title=workout.title,
        scheduled_date=workout.scheduled_date,
        status=workout.status,
        notes=workout.notes,
        exercises=exercises,
        created_at=workout.created_at,
    )


def create_workout(db: Session, user_id: int, data: WorkoutCreate) -> WorkoutResponse:
    
    workout = Workout(
        user_id=user_id,
        title=data.title,
        scheduled_date=data.scheduled_date,
        notes=data.notes,
    )

    db.add(workout)
    db.flush()  # get workout.id without committing

    for ex in data.exercises:
        workout_exercise = WorkoutExercise(
            workout_id=workout.id,
            exercise_id=ex.exercise_id,
            sets=ex.sets,
            reps=ex.reps,
            weight=ex.weight,
        )
        db.add(workout_exercise)

    db.commit()
    db.refresh(workout)

    return _build_response(workout)


def get_workouts(db: Session, user_id: int) -> list[WorkoutResponse]:
    """List all workouts for this user, sorted by date."""
    workouts = db.query(Workout).filter(
        Workout.user_id == user_id
    ).order_by(Workout.scheduled_date).all()

    return [_build_response(w) for w in workouts]


def get_workout(db: Session, user_id: int, workout_id: int) -> WorkoutResponse:
    """Get one workout. Check ownership."""
    workout = db.query(Workout).filter(Workout.id == workout_id).first()

    if not workout:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout not found",
        )

    if workout.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not your workout",
        )

    return _build_response(workout)


def update_workout(db: Session, user_id: int, workout_id: int, data: WorkoutUpdate) -> WorkoutResponse:
    """Update workout details (title, date, notes). Not exercises."""
    workout = db.query(Workout).filter(Workout.id == workout_id).first()

    if not workout:
        raise HTTPException(status_code=404, detail="Workout not found")

    if workout.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not your workout")

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(workout, field, value)

    db.commit()
    db.refresh(workout)

    return _build_response(workout)


def update_workout_exercise(
    db: Session,
    user_id: int,
    workout_id: int,
    exercise_id: int,
    data: WorkoutExerciseUpdate,
) -> WorkoutResponse:
    """
    Update a specific exercise within a workout.
    E.g., mark it completed, change sets/reps.

    Bonus: if ALL exercises are completed, auto-complete the workout.
    """
    workout = db.query(Workout).filter(Workout.id == workout_id).first()

    if not workout:
        raise HTTPException(status_code=404, detail="Workout not found")

    if workout.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not your workout")

    # Find the specific exercise in this workout
    workout_exercise = db.query(WorkoutExercise).filter(
        WorkoutExercise.workout_id == workout_id,
        WorkoutExercise.exercise_id == exercise_id,
    ).first()

    if not workout_exercise:
        raise HTTPException(status_code=404, detail="Exercise not in this workout")

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(workout_exercise, field, value)

    # Auto-complete: if every exercise is done, mark workout as completed
    all_done = all(ex.is_completed for ex in workout.exercises)
    if all_done:
        workout.status = WorkoutStatus.COMPLETED

    db.commit()
    db.refresh(workout)

    return _build_response(workout)


def delete_workout(db: Session, user_id: int, workout_id: int) -> None:
    """Delete a workout and all its exercises."""
    workout = db.query(Workout).filter(Workout.id == workout_id).first()

    if not workout:
        raise HTTPException(status_code=404, detail="Workout not found")

    if workout.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not your workout")

    db.delete(workout)
    db.commit()