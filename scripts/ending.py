"""ending.py - contracts ending soon whose holder has apps."""
from datetime import date

def at_risk(contracts, inventory, today, days=45):
    soon = {c["person"] for c in contracts
            if 0 <= (date.fromisoformat(c["ends"]) - today).days <= days}
    return sorted((a["builder"], a["name"]) for a in inventory if a["builder"] in soon)

if __name__ == "__main__":
    print(at_risk([{"person": "kai", "ends": "2027-01-15"}],
                  [{"builder": "kai", "name": "route planner"}], date(2026, 12, 20)))
