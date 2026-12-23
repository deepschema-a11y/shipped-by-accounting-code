"""redact.py - mask likely secrets before sharing code for review."""
import re

SECRET = re.compile(r"(?i)((?:api[_-]?key|secret|token|password)\s*[:=]\s*['\"])[^'\"]+")

def redact(text):
    return SECRET.sub(r"\1[removed]", text)

if __name__ == "__main__":
    print(redact('api_key = "abc123def456"'))
