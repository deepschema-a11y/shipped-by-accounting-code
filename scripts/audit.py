"""audit.py - one structured, safe log line."""
import json
from datetime import datetime, timezone

HIDE = {"password", "token", "secret", "salary"}

def line(user, action, record, **extra):
    safe = {k: ("[hidden]" if k in HIDE else v) for k, v in extra.items()}
    return json.dumps({"at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                       "user": user, "action": action, "record": record, **safe})

if __name__ == "__main__":
    print(line("dana", "export", "rates", rows=412, token="abc"))
