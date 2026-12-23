"""triggers.py - column or field names that call for a specialist."""
import re

CALL = {"health": r"diagnos|medical|sick|disab",
        "payment": r"card_?number|cvv|iban",
        "identity": r"passport|national_?id|licence_?no",
        "children": r"child|pupil|guardian"}

def calls(columns):
    return sorted({k for k, p in CALL.items()
                   for c in columns if re.search(p, c, re.I)})

if __name__ == "__main__":
    print(calls(["driver", "licence_no", "sick_days"]))
