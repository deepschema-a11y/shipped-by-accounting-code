"""unusual.py - days whose activity is far above the usual."""
from statistics import median

def spikes(daily, factor=4, floor=50):
    """daily: {date: count}"""
    if len(daily) < 7:
        return []
    usual = median(daily.values())
    return sorted(d for d, n in daily.items() if n > max(floor, factor * usual))

if __name__ == "__main__":
    print(spikes({f"d{i}": 20 for i in range(1, 8)} | {"d8": 900}))
