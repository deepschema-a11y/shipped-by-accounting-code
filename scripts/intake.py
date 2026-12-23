"""intake.py - turns declarations into an ordered review list.

decl.csv: name,data,public,users
"""
import csv
import sys

WEIGHT = {"none": 0, "internal": 2, "personal": 4, "confidential": 4, "regulated": 5}

def priority(r):
    return WEIGHT.get(r["data"], 3) * (3 if r["public"] != "no" else 1) + \
        (2 if int(r["users"]) > 10 else 0)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for r in sorted(csv.DictReader(f), key=priority, reverse=True):
            print(priority(r), r["name"])
