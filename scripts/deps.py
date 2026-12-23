"""deps.py - lists unpinned or unfamiliar packages in package.json."""
import json
import sys

def review(doc, known):
    out = {"unpinned": [], "unknown": []}
    for section in ("dependencies", "devDependencies"):
        for name, version in doc.get(section, {}).items():
            if version[:1] in "^~*>" or version == "latest":
                out["unpinned"].append(name)
            if name not in known:
                out["unknown"].append(name)
    return out

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        print(review(json.load(f), {"react", "react-dom"}))
