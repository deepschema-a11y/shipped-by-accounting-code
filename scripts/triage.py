"""triage.py - where a ticket about a built app should go."""
def route(app, problem):
    if problem in ("data exposed", "wrong person can see"):
        return "security now"
    if problem == "cannot sign in":
        return "service desk"
    if app is None:
        return "record it, then platform team"
    return {"listed": app["builder"], "assisted": "platform team",
            "adopted": "application support"}[app["level"]]

if __name__ == "__main__":
    print(route({"level": "assisted", "builder": "dana"}, "report is wrong"))
