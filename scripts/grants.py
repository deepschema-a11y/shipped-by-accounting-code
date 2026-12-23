"""grants.py - apps with broad permissions and few or stale users.

grants.csv: app,scopes,users,last_used
"""
import csv
import sys
from datetime import date

BROAD = ("readwrite", "full", "mail.read", "files.read.all")

def concerns(rows, today, stale=90):
    out = []
    for r in rows:
        broad = any(b in r["scopes"].lower() for b in BROAD)
        old = (today - date.fromisoformat(r["last_used"])).days > stale
        if broad and (old or int(r["users"]) < 3):
            out.append((r["app"], "stale" if old else "few users"))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print(concerns(csv.DictReader(f), date.today()))
