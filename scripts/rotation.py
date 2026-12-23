"""rotation.py - keys due for rotation or without an owner."""
from datetime import date

def due(keys, today, max_age=180):
    out = []
    for k in keys:
        age = (today - date.fromisoformat(k["created"])).days
        if age > max_age or not k.get("owner"):
            out.append((k["name"], age, k.get("owner") or "no owner"))
    return out

if __name__ == "__main__":
    print(due([{"name": "rates-read", "created": "2026-03-01", "owner": "dana"}],
              date(2026, 12, 20)))
