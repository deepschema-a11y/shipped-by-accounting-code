"""weigh.py - weighted comparison of candidate platforms."""
WEIGHTS = {"sso": 3, "inventory": 3, "sharing": 3, "connectors": 2, "export": 1, "logs": 2}

def score(platform):
    return sum(WEIGHTS[k] * platform.get(k, 0) for k in WEIGHTS)

if __name__ == "__main__":
    print(score({"sso": 1, "inventory": 1, "sharing": 1, "logs": 1}))
    print(score({"sso": 1, "export": 1}))
