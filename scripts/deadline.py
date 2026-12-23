"""deadline.py - time remaining from when you became aware."""
from datetime import datetime, timedelta, timezone

def remaining(aware, now, hours=72):
    left = aware + timedelta(hours=hours) - now
    return round(left.total_seconds() / 3600, 1)

if __name__ == "__main__":
    a = datetime(2026, 12, 14, 9, tzinfo=timezone.utc)
    print(remaining(a, datetime(2026, 12, 15, 9, tzinfo=timezone.utc)))
