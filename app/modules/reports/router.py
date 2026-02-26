from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from datetime import date
from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.modules.reports.schemas import SummaryResponse, HistoryResponse
from app.modules.reports import service

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/summary", response_model=SummaryResponse)
def get_summary(
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    """GET /reports/summary — your overall workout stats."""
    return service.get_summary(db=db, user_id=user_id)


@router.get("/history", response_model=HistoryResponse)
def get_history(
    period: str = Query(default="week", description="week, month, 3months, or custom"),
    start_date: date | None = Query(default=None, description="For custom period"),
    end_date: date | None = Query(default=None, description="For custom period"),
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    """
    GET /reports/history?period=week
    GET /reports/history?period=custom&start_date=2026-01-01&end_date=2026-02-25
    """
    return service.get_history(
        db=db, user_id=user_id, period=period,
        start_date=start_date, end_date=end_date,
    )