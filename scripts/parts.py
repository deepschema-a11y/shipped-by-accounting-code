"""parts.py - what a project folder appears to contain."""
import os
import sys

MARKERS = {"front end": (".tsx", ".jsx", ".vue", ".svelte", ".html"),
           "database scripts": (".sql",),
           "config or secrets": (".env",),
           "manifest": ("package.json", "requirements.txt")}

def parts(root):
    found = {k: 0 for k in MARKERS}
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", "node_modules")]
        for f in files:
            for k, ends in MARKERS.items():
                found[k] += f.endswith(ends)
    return found

if __name__ == "__main__":
    print(parts(sys.argv[1]))
