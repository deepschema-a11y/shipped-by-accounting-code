"""summarize.py - send totals, never the underlying rows."""
from collections import defaultdict

def weekly(rows, minimum=5):
    totals = defaultdict(lambda: [0, 0])
    for r in rows:
        totals[r["week"]][0] += 1
        totals[r["week"]][1] += r["on_time"]
    return {w: {"shipments": n, "on_time": round(ok / n, 2)}
            for w, (n, ok) in totals.items() if n >= minimum}

if __name__ == "__main__":
    print(weekly([{"week": 49, "on_time": 1}] * 6))
