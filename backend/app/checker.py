import time
import httpx
from datetime import datetime

from app.models import Check, Monitor
from app.alert import send_alert
from app.status_utils import is_status_expected


def run_check(db, monitor: Monitor):
    start = time.time()

    previous_state = monitor.is_up

    try:
        response = httpx.get(
            monitor.url,
            timeout=5,
            follow_redirects=True
        )

        response_time = int((time.time() - start) * 1000)

        # 🔥 Updated logic here
        is_success = is_status_expected(
            response.status_code,
            monitor.expected_status
        )

        check = Check(
            monitor_id=monitor.id,
            status_code=response.status_code,
            response_time_ms=response_time,
            is_success=is_success
        )

        if is_success:
            monitor.consecutive_failures = 0
            monitor.is_up = True
        else:
            monitor.consecutive_failures += 1

            if monitor.consecutive_failures >= monitor.failure_threshold:
                monitor.is_up = False

        monitor.last_checked_at = datetime.utcnow()

    except Exception:
        response_time = int((time.time() - start) * 1000)

        check = Check(
            monitor_id=monitor.id,
            status_code=None,
            response_time_ms=response_time,
            is_success=False
        )

        monitor.consecutive_failures += 1

        if monitor.consecutive_failures >= monitor.failure_threshold:
            monitor.is_up = False

        monitor.last_checked_at = datetime.utcnow()

    # 🚨 ALERT LOGIC (State Transition Check)
    if previous_state and not monitor.is_up:
        send_alert(monitor, "DOWN")

    if not previous_state and monitor.is_up:
        send_alert(monitor, "RECOVERY")

    db.add(check)
    db.commit()
