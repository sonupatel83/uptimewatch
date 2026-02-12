from pydantic import BaseModel, HttpUrl
from typing import Optional
from datetime import datetime


class MonitorCreate(BaseModel):
    url: HttpUrl
    expected_status: str = "200"
    interval_seconds: int = 60
    failure_threshold: int = 3

class MonitorUpdate(BaseModel):
    expected_status: Optional[str] = None
    interval_seconds: Optional[int] = None
    failure_threshold: Optional[int] = None


class MonitorOut(BaseModel):
    id: int
    url: str
    expected_status: str
    interval_seconds: int
    is_up: bool
    last_checked_at: Optional[datetime]
    created_at: datetime
    uptime_percentage: float = 0.0
    failure_threshold: int
    consecutive_failures: int

    class Config:
        from_attributes = True


class CheckOut(BaseModel):
    id: int
    monitor_id: int
    status_code: int | None
    response_time_ms: int | None
    is_success: bool
    checked_at: datetime

    class Config:
        from_attributes = True
