"""fake_rows.py - invented driver rows with realistic shape."""
import csv
import random
import sys

FIRST = ["Ana", "Ben", "Chi", "Dev", "Eli", "Fay"]
LAST = ["Ash", "Birch", "Cedar", "Elm", "Fir", "Oak"]

def rows(n, seed=7):
    r = random.Random(seed)
    for i in range(1, n + 1):
        yield {"id": f"D{i:04d}", "name": f"{r.choice(FIRST)} {r.choice(LAST)}",
               "depot": r.choice(["Leeds", "Hull", "Derby"]),
               "hours": r.randint(20, 48)}

if __name__ == "__main__":
    w = csv.DictWriter(sys.stdout, fieldnames=["id", "name", "depot", "hours"])
    w.writeheader()
    w.writerows(rows(10))
