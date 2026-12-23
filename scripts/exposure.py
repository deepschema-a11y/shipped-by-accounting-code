"""exposure.py - a plain description of who could be affected."""
def describe(records, people, reachable_by, days):
    return (f"{records:,} records about {people:,} people, reachable by "
            f"{reachable_by} for {days} days")

if __name__ == "__main__":
    print(describe(1800, 640, "anyone with the link", 41))
