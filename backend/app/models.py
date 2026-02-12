from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Monitor(Base):
    __tablename__ = "monitors"

    id = Column(Integer, primary_key=True, index=True)

    url = Column(String(255), nullable=False)

    # 🔥 Changed from Integer → String
    # Now supports: "200", "2xx", "2xx,3xx", "200,204"
    expected_status = Column(String(50), default="200")

    interval_seconds = Column(Integer, default=60)

    is_up = Column(Boolean, default=False)
    last_checked_at = Column(DateTime, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    failure_threshold = Column(Integer, default=3)
    consecutive_failures = Column(Integer, default=0)

    # Relationship
    checks = relationship("Check", back_populates="monitor")


class Check(Base):
    __tablename__ = "checks"

    id = Column(Integer, primary_key=True, index=True)

    monitor_id = Column(Integer, ForeignKey("monitors.id"), nullable=False)

    status_code = Column(Integer, nullable=True)
    response_time_ms = Column(Integer, nullable=True)
    is_success = Column(Boolean, default=False)

    checked_at = Column(DateTime, default=datetime.utcnow)

    monitor = relationship("Monitor", back_populates="checks")
