"""rules.py - a table of rules with owner and confirmation status."""
def unconfirmed(rules):
    return [r["rule"] for r in rules if not r.get("confirmed_by")]

if __name__ == "__main__":
    print(unconfirmed([{"rule": "night starts at 03:00", "confirmed_by": "payroll"},
                       {"rule": "round fees up to the hour"}]))
