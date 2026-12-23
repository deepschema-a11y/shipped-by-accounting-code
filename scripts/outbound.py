"""outbound.py - external hosts named in a project's source files."""
import os
import re
import sys

URL = re.compile(r"https?://([A-Za-z0-9.-]+)")

def hosts(root):
    found = set()
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", "node_modules")]
        for name in files:
            try:
                with open(os.path.join(folder, name), encoding="utf-8") as f:
                    found.update(h.lower() for h in URL.findall(f.read()))
            except (UnicodeDecodeError, OSError):
                pass
    return sorted(found - {"localhost", "www.w3.org"})

if __name__ == "__main__":
    print("\n".join(hosts(sys.argv[1])))
