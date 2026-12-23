"""dump_check.py - does a CSV export look complete compared with the last one?"""
import csv
import sys

def count(path):
    with open(path, newline="") as f:
        return sum(1 for _ in csv.reader(f)) - 1

def suspicious(old, new, max_drop=0.1):
    return new < old * (1 - max_drop)

if __name__ == "__main__":
    a, b = count(sys.argv[1]), count(sys.argv[2])
    print(a, b, "CHECK" if suspicious(a, b) else "ok")
