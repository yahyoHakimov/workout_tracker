from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.modules.exercises.models import Exercise
from app.modules.exercises.schemas import ExerciseCreate, ExerciseUpdate, ExerciseResponse


def create_exercise(db: Session, data: ExerciseCreate) -> Exercise:
    exercise = Exercise(
        name=data.name,
        category=data.category,
        description=data.description,
    )

    db.add(exercise)
    db.commit()
    db.refresh(exercise)

    return exercise


def get_exercises(db: Session) -> list[Exercise]:
    return db.query(Exercise).all()


def get_exercise(db: Session, exercise_id: int) -> Exercise:
    exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()

    if not exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exercise not found",
        )

    return exercise


def update_exercise(db: Session, exercise_id: int, data: ExerciseUpdate) -> Exercise:
    exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()

    if not exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exercise not found",
        )

    # Partial update — only change fields that were sent
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(exercise, field, value)

    db.commit()
    db.refresh(exercise)

    return exercise


def delete_exercise(db: Session, exercise_id: int) -> None:
    exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()

    if not exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exercise not found",
        )

    db.delete(exercise)
    db.commit()