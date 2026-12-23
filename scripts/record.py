"""record.py - validates an inventory row."""
REQUIRED = ["name", "address", "builder", "owner", "platform", "account",
            "data", "access", "status", "review"]

def problems(row):
    out = [f"missing {k}" for k in REQUIRED if not row.get(k)]
    if row.get("owner") and row.get("owner") == row.get("builder"):
        out.append("owner is the builder: confirm they can accept the risk")
    return out

if __name__ == "__main__":
    print(problems({"name": "rates", "builder": "dana", "owner": "dana"}))
