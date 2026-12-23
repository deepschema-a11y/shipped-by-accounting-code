"""shares.py - public shares without an expiry, from a sharing export."""
import csv
import sys

def open_shares(rows):
    return [(r["item"], r["owner"]) for r in rows
            if r["audience"].lower() in ("anyone", "public") and not r["expires"]]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for item, owner in open_shares(csv.DictReader(f)):
            print(item, owner)
