"""model_io.py - limit what goes in and check what comes out."""
import html

SEND = {"subject", "body"}
LABELS = {"delay", "damage", "billing", "other"}

def outgoing(record):
    return {k: v[:4000] for k, v in record.items() if k in SEND}

def incoming(label):
    label = label.strip().lower()
    return label if label in LABELS else "other"

def shown(text):
    return html.escape(text)

if __name__ == "__main__":
    print(outgoing({"subject": "Late", "body": "x", "salary": "1"}))
    print(incoming("DELETE ALL"), shown("<script>"))
