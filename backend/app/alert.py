def send_alert(monitor, alert_type: str):
    """
    alert_type: "DOWN" or "RECOVERY"
    """

    if alert_type == "DOWN":
        print(f"🚨 ALERT: {monitor.url} is DOWN")
    elif alert_type == "RECOVERY":
        print(f"✅ RECOVERY: {monitor.url} is back UP")
