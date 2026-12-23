"""merge.py - combines platform exports into one inventory.

Each CSV: name,owner,platform
"""
import csv
import sys

def merge(files):
    seen = {}
    for path in files:
        with open(path, newline="") as f:
            for r in csv.DictReader(f):
                key = (r["platform"].lower(), r["name"].strip().lower())
                seen.setdefault(key, r)
    return list(seen.values())

if __name__ == "__main__":
    rows = merge(sys.argv[1:])
    print(len(rows), "items;", sum(not r["owner"] for r in rows), "without owner")
