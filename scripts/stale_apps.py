"""stale_apps.py - candidates for retirement."""
from datetime import date

def candidates(apps, today, idle=90):
    out = []
    for a in apps:
        reasons = []
        if (today - a["last_used"]).days > idle:
            reasons.append("idle")
        if a["review"] < today:
            reasons.append("review overdue")
        if not a.get("owner"):
            reasons.append("no owner")
        if reasons:
            out.append((a["name"], reasons))
    return out

if __name__ == "__main__":
    print(candidates([{"name": "old", "last_used": date(2026, 6, 1),
                       "review": date(2026, 9, 1), "owner": ""}], date(2026, 12, 1)))
