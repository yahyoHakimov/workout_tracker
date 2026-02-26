from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import date, timedelta

from app.modules.workouts.models import Workout, WorkoutStatus
from app.modules.workouts.service import _build_response
from app.modules.reports.schemas import SummaryResponse, HistoryResponse


def get_summary(db: Session, user_id: int) -> SummaryResponse:
    """
    Overall stats for the user.
    Counts all workouts, splits by status, calculates percentage.
    """
    workouts = db.query(Workout).filter(Workout.user_id == user_id).all()

    total = len(workouts)
    completed = sum(1 for w in workouts if w.status == WorkoutStatus.COMPLETED)
    pending = total - completed
    completion_rate = round((completed / total) * 100, 1) if total > 0 else 0.0
    # ↑ guard against division by zero when user has no workouts

    return SummaryResponse(
        total_workouts=total,
        completed=completed,
        pending=pending,
        completion_rate=completion_rate,
    )


def get_history(
    db: Session,
    user_id: int,
    period: str,
    start_date: date | None = None,
    end_date: date | None = None,
) -> HistoryResponse:
    """
    Workout history filtered by time period.

    Periods:
        "week"     → last 7 days
        "month"    → last 30 days
        "3months"  → last 90 days
        "custom"   → use start_date and end_date params
    """
    today = date.today()

    if period == "week":
        filter_start = today - timedelta(days=7)
        filter_end = today
    elif period == "month":
        filter_start = today - timedelta(days=30)
        filter_end = today
    elif period == "3months":
        filter_start = today - timedelta(days=90)
        filter_end = today
    elif period == "custom":
        if not start_date or not end_date:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Custom period requires start_date and end_date",
            )
        filter_start = start_date
        filter_end = end_date
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid period. Use: week, month, 3months, or custom",
        )

    workouts = db.query(Workout).filter(
        Workout.user_id == user_id,
        Workout.scheduled_date >= filter_start,
        Workout.scheduled_date <= filter_end,
    ).order_by(Workout.scheduled_date).all()

    total = len(workouts)
    completed = sum(1 for w in workouts if w.status == WorkoutStatus.COMPLETED)
    completion_rate = round((completed / total) * 100, 1) if total > 0 else 0.0

    return HistoryResponse(
        period=period,
        workouts=[_build_response(w) for w in workouts],
        total=total,
        completed=completed,
        completion_rate=completion_rate,
    )