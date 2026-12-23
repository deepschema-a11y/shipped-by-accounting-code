"""leaver.py - everything in the inventory tied to a person."""
def holdings(inventory, person):
    out = {"owns": [], "built": [], "runs_as": []}
    for app in inventory:
        if app.get("owner") == person:
            out["owns"].append(app["name"])
        if app.get("builder") == person:
            out["built"].append(app["name"])
        if app.get("runs_as") == person:
            out["runs_as"].append(app["name"])
    return out

if __name__ == "__main__":
    print(holdings([{"name": "rates", "builder": "dana", "runs_as": "dana"}], "dana"))
