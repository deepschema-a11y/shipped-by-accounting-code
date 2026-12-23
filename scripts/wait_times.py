"""wait_times.py - how long requests wait, by team. requests.csv: team,opened,closed"""
import csv
import sys
from datetime import date
from statistics import median

def waits(rows, today):
    out = {}
    for r in rows:
        end = date.fromisoformat(r["closed"]) if r["closed"] else today
        out.setdefault(r["team"], []).append((end - date.fromisoformat(r["opened"])).days)
    return {t: median(v) for t, v in out.items()}

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print(waits(csv.DictReader(f), date.today()))
