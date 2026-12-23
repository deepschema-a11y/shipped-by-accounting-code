"""first.py - order the first tests by likely reach."""
def first(apps, n=5):
    return [a["name"] for a in
            sorted(apps, key=lambda a: (a.get("public", True), a.get("users", 0)),
                   reverse=True)[:n]]

if __name__ == "__main__":
    print(first([{"name": "a", "users": 40, "public": False},
                 {"name": "b", "users": 3, "public": True}]))
