"""hosting.py - published app addresses visited from the company network.

dns.csv: client,host
"""
import csv
import sys
from collections import Counter

SUFFIXES = (".lovable.app", ".replit.app", ".base44.app", ".netlify.app",
            ".vercel.app", ".supabase.co")

def apps(rows):
    hosts = Counter()
    for r in rows:
        h = r["host"].lower().rstrip(".")
        if h.endswith(SUFFIXES):
            hosts[h] += 1
    return hosts.most_common()

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for host, n in apps(csv.DictReader(f)):
            print(n, host)
