"""columns.py - column names that suggest sensitive data."""
import re

HINTS = {"personal": r"name|email|phone|address|birth|driver|licen[cs]e",
         "regulated": r"ssn|national_?id|passport|health|diagnos|iban|card",
         "confidential": r"salary|margin|rate|price|contract"}

def classify(columns):
    found = {}
    for label, pattern in HINTS.items():
        hits = [c for c in columns if re.search(pattern, c, re.I)]
        if hits:
            found[label] = hits
    return found

if __name__ == "__main__":
    print(classify(["driver_name", "home_address", "lane_rate", "notes"]))
