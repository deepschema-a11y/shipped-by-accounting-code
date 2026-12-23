"""program_numbers.py - the five program numbers from the inventory."""
from statistics import median

def report(apps):
    if not apps:
        return {}
    reds = [a["age_days"] for a in apps if a["tier"] == "red" and a["status"] == "open"]
    decided = [a["days_to_decision"] for a in apps if a.get("days_to_decision") is not None]
    return {"known": len(apps),
            "owned": round(sum(bool(a.get("owner")) for a in apps) / len(apps), 2),
            "red_open": len(reds), "oldest_red": max(reds, default=0),
            "median_days": median(decided) if decided else None,
            "on_platform": round(sum(a.get("approved_platform", False)
                                     for a in apps) / len(apps), 2)}
