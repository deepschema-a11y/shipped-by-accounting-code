"""sla.py - share of requests answered within the promised time."""
LIMIT = {"sandbox": 0, "workspace": 1, "view": 5, "review": 5}

def met(requests):
    """requests: dicts with kind and days."""
    if not requests:
        return None
    return round(sum(r["days"] <= LIMIT[r["kind"]] for r in requests) / len(requests), 2)

if __name__ == "__main__":
    print(met([{"kind": "sandbox", "days": 0}, {"kind": "view", "days": 9}]))
