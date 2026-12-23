"""nights.py - count nights away using a stated rule."""
from datetime import datetime, time, timedelta

def nights(start, end, cutoff=time(3, 0)):
    """A night counts if the driver is away at the cutoff time."""
    point = datetime.combine(start.date(), cutoff)
    count = 0
    while point <= end:
        if point > start:
            count += 1
        point += timedelta(days=1)
    return count

if __name__ == "__main__":
    print(nights(datetime(2026, 12, 1, 23), datetime(2026, 12, 2, 5)))
    print(nights(datetime(2026, 12, 1, 8), datetime(2026, 12, 3, 18)))
