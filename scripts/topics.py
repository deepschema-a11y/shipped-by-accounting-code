"""topics.py - what people ask at office hours, to aim training."""
import csv
import sys
from collections import Counter

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for topic, n in Counter(r["topic"] for r in csv.DictReader(f)).most_common(5):
            print(n, topic)
