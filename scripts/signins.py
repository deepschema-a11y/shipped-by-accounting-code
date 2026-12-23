"""signins.py - AI builders and similar tools seen in a sign-in export.

signins.csv: user,app,date
"""
import csv
import sys
from collections import defaultdict

BUILDERS = ("lovable", "replit", "base44", "bolt", "v0", "cursor", "netlify",
            "vercel", "supabase", "claude", "chatgpt")

def builders(rows):
    seen = defaultdict(set)
    for r in rows:
        app = r["app"].lower()
        for b in BUILDERS:
            if b in app:
                seen[b].add(r["user"])
    return {k: len(v) for k, v in sorted(seen.items(), key=lambda x: -len(x[1]))}

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print(builders(csv.DictReader(f)))
