"""secret_scan.py - finds likely secrets in a project folder."""
import os
import re
import sys

PATTERNS = {
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "aws key id": r"\bAKIA[0-9A-Z]{16}\b",
    "generic": r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]{12,}['\"]",
}
SKIP = {".git", "node_modules"}

def scan(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in files:
            path = os.path.join(folder, name)
            try:
                with open(path, encoding="utf-8") as f:
                    for n, line in enumerate(f, 1):
                        for label, pattern in PATTERNS.items():
                            if re.search(pattern, line):
                                yield path, n, label
            except (UnicodeDecodeError, OSError):
                continue

if __name__ == "__main__":
    for hit in scan(sys.argv[1]):
        print("%s:%d %s" % hit)
