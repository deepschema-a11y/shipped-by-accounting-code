"""manifest.py - permissions of a browser extension that deserve a look."""
import json
import sys

RISKY = {"tabs", "cookies", "history", "webRequest", "scripting", "<all_urls>",
         "*://*/*", "clipboardRead", "downloads"}

def risky(manifest):
    asked = set(manifest.get("permissions", [])) | set(manifest.get("host_permissions", []))
    for script in manifest.get("content_scripts", []):
        asked |= set(script.get("matches", []))
    return sorted(asked & RISKY)

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        print(risky(json.load(f)))
