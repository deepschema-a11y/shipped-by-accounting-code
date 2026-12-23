"""agenda.py - build the agenda from the inventory."""
def agenda(apps):
    return {"red open": [a["name"] for a in apps if a["tier"] == "red" and a["status"] == "open"],
            "no owner": [a["name"] for a in apps if not a.get("owner")],
            "adoption candidates": [a["name"] for a in apps if a.get("users", 0) > 50]}

if __name__ == "__main__":
    print(agenda([{"name": "rates", "tier": "red", "status": "open", "users": 60}]))
