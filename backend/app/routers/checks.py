from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.deps import get_db
from app.models import Monitor
from app.checker import run_check
from app.models import Check
from app.schemas import CheckOut

router = APIRouter(prefix="/checks", tags=["Checks"])


@router.post("/run/{monitor_id}")
def run_check_for_monitor(
    monitor_id: int,
    db: Session = Depends(get_db)
):
    monitor = db.query(Monitor).filter(Monitor.id == monitor_id).first()
    if not monitor:
        raise HTTPException(status_code=404, detail="Monitor not found")

    run_check(db, monitor)
    return {"message": "Check executed successfully"}


@router.get("/monitor/{monitor_id}", response_model=list[CheckOut])
def get_checks_for_monitor(
    monitor_id: int,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    return (
        db.query(Check)
        .filter(Check.monitor_id == monitor_id)
        .order_by(Check.checked_at.desc())
        .limit(limit)
        .all()
    )


@router.get("/monitor/{monitor_id}/trend")
def get_response_time_trend(
    monitor_id: int,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    checks = (
        db.query(Check)
        .filter(Check.monitor_id == monitor_id)
        .order_by(Check.checked_at.desc())
        .limit(limit)
        .all()
    )

    return [
        {
            "checked_at": check.checked_at,
            "response_time_ms": check.response_time_ms
        }
        for check in reversed(checks)
    ]
