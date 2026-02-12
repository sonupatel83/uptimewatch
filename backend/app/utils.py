from sqlalchemy.orm import Session
from app.models import Check


def calculate_uptime_percentage(db: Session, monitor_id: int) -> float:
    total = db.query(Check).filter(Check.monitor_id == monitor_id).count()
    if total == 0:
        return 0.0

    success = (
        db.query(Check)
        .filter(Check.monitor_id == monitor_id, Check.is_success == True)
        .count()
    )

    return round((success / total) * 100, 2)
