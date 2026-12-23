"""ct_names.py - names from a certificate transparency export that mention you.

names.txt: one hostname per line
"""
import sys

def mine(names, markers=("calder", "calderfreight")):
    return sorted({n.lower().lstrip("*.") for n in names
                   if any(m in n.lower() for m in markers)})

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        print("\n".join(mine(f.read().split())))
