"""outgoing.py - hold drafts that mention things the agent should not send."""
import re

HOLD = re.compile(r"(?i)\brate (sheet|card)\b|\bmargin\b|\bIBAN\b|password")

def decide(draft, attachments):
    reasons = []
    if attachments:
        reasons.append("has attachments")
    if HOLD.search(draft):
        reasons.append("sensitive wording")
    return ("hold", reasons) if reasons else ("ready for review", [])

if __name__ == "__main__":
    print(decide("Please find our margin below", []))
