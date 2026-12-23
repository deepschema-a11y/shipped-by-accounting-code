"""tier.py - assigns green, amber or red."""
def tier(app):
    if (app["access"] == "public" and app["data"] != "none") or \
       app["data"] == "regulated" or app.get("moves_money") or app.get("decides_on_people"):
        return "red"
    if app["data"] in ("internal", "personal", "confidential") or \
       app.get("writes") or app.get("users", 0) > 25:
        return "amber"
    if "unknown" in (app["data"], app["access"]):
        return "amber"
    return "green"

if __name__ == "__main__":
    print(tier({"data": "personal", "access": "public"}))
    print(tier({"data": "none", "access": "company", "users": 4}))
