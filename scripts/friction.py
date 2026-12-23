"""friction.py - compares the two routes."""
ROUTES = {"paved": [("request workspace", 1), ("build", 4), ("light review", 1)],
          "unofficial": [("sign up", 0), ("build", 4)]}

def days(route):
    return sum(d for _, d in ROUTES[route])

if __name__ == "__main__":
    for r in ROUTES:
        print(r, len(ROUTES[r]), "steps,", days(r), "days")
