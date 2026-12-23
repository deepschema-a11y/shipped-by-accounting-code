"""followups.py - promises made in interviews and not yet kept."""
from datetime import date

def overdue(promises, today):
    return sorted((p["due"], p["team"], p["what"]) for p in promises
                  if not p["done"] and date.fromisoformat(p["due"]) < today)

if __name__ == "__main__":
    print(overdue([{"team": "ops", "what": "shipment view", "due": "2026-12-01",
                    "done": False}], date(2026, 12, 20)))
