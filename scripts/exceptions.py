"""exceptions.py - accepted risks that have expired or lack an approver."""
from datetime import date

def review_needed(items, today):
    out = []
    for i in items:
        if not i.get("approver"):
            out.append((i["app"], "no approver"))
        elif date.fromisoformat(i["expires"]) < today:
            out.append((i["app"], "expired"))
    return out

if __name__ == "__main__":
    print(review_needed([{"app": "rates", "approver": "head of finance",
                          "expires": "2026-11-30"}], date(2026, 12, 20)))
