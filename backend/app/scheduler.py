import time
import threading
from datetime import datetime

from app.database import SessionLocal
from app.models import Monitor
from app.checker import run_check


def scheduler_loop():
    print("🚀 Optimized auto scheduler started...")

    while True:
        db = SessionLocal()
        try:
            monitors = db.query(Monitor).all()
            now = datetime.utcnow()

            for monitor in monitors:

                # If never checked before
                if monitor.last_checked_at is None:
                    print(f"🔄 First check for {monitor.url}")
                    run_check(db, monitor)
                    continue

                # Calculate elapsed time
                elapsed = (now - monitor.last_checked_at).total_seconds()

                if elapsed >= monitor.interval_seconds:
                    print(f"🔄 Auto check for {monitor.url}")
                    run_check(db, monitor)

        except Exception as e:
            print("Scheduler error:", e)

        finally:
            db.close()

        time.sleep(1)  # Poll every second


def start_scheduler():
    thread = threading.Thread(target=scheduler_loop, daemon=True)
    thread.start()
