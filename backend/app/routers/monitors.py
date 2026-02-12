from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models import Monitor
from app.schemas import MonitorCreate, MonitorUpdate, MonitorOut
from app.deps import get_db
from app.utils import calculate_uptime_percentage

router = APIRouter(prefix="/monitors", tags=["Monitors"])


@router.post("/", response_model=MonitorOut)
def create_monitor(data: MonitorCreate, db: Session = Depends(get_db)):
    existing = db.query(Monitor).filter(Monitor.url == str(data.url)).first()
    if existing:
        raise HTTPException(
            status_code=400,
            detail="This endpoint is already being monitored."
        )
    monitor = Monitor(
        url=str(data.url),
        expected_status=data.expected_status,
        interval_seconds=data.interval_seconds,
        failure_threshold=data.failure_threshold,
        is_up=True,
        last_checked_at=None
    )
    db.add(monitor)
    db.commit()
    db.refresh(monitor)
    return monitor


@router.get("/", response_model=list[MonitorOut])
def list_monitors(db: Session = Depends(get_db)):
    monitors = (
        db.query(Monitor)
        .order_by(
            Monitor.is_up.asc(),
            Monitor.last_checked_at.desc().nullslast()
        )
        .all()
    )

    result = []
    for monitor in monitors:
        monitor.uptime_percentage = calculate_uptime_percentage(db, monitor.id)
        result.append(monitor)

    return result



@router.get("/{monitor_id}", response_model=MonitorOut)
def get_monitor(monitor_id: int, db: Session = Depends(get_db)):
    monitor = db.query(Monitor).filter(Monitor.id == monitor_id).first()
    if not monitor:
        raise HTTPException(status_code=404, detail="Monitor not found")
    return monitor



@router.put("/{monitor_id}", response_model=MonitorOut)
def update_monitor(
    monitor_id: int,
    data: MonitorUpdate,
    db: Session = Depends(get_db)
):
    monitor = db.query(Monitor).filter(Monitor.id == monitor_id).first()
    if not monitor:
        raise HTTPException(status_code=404, detail="Monitor not found")

    if data.expected_status is not None:
        monitor.expected_status = data.expected_status
    if data.interval_seconds is not None:
        monitor.interval_seconds = data.interval_seconds

    db.commit()
    db.refresh(monitor)
    return monitor



@router.delete("/{monitor_id}")
def delete_monitor(monitor_id: int, db: Session = Depends(get_db)):
    monitor = db.query(Monitor).filter(Monitor.id == monitor_id).first()
    if not monitor:
        raise HTTPException(status_code=404, detail="Monitor not found")

    db.delete(monitor)
    db.commit()
    return {"message": "Monitor deleted successfully"}
