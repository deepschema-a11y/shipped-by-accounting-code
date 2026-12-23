"""chase.py - which contacts are overdue for a follow up."""
from datetime import date

def chase(contacts, today):
    wait = {"red": 0, "amber": 5, "green": 30}
    return [c["app"] for c in contacts
            if not c["replied"] and (today - c["sent"]).days > wait[c["tier"]]]

if __name__ == "__main__":
    print(chase([{"app": "rates", "tier": "red", "replied": False,
                  "sent": date(2026, 12, 1)}], date(2026, 12, 2)))
