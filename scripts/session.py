"""session.py - is this session still acceptable?"""
from datetime import datetime, timedelta

def acceptable(issued, last_seen, now, max_age=12, max_idle=1):
    return (now - issued < timedelta(hours=max_age) and
            now - last_seen < timedelta(hours=max_idle))

if __name__ == "__main__":
    t = datetime(2026, 12, 1, 8)
    print(acceptable(t, t + timedelta(hours=3), t + timedelta(hours=3, minutes=30)))
    print(acceptable(t, t + timedelta(hours=3), t + timedelta(hours=6)))
