"""names.py - check names against the pattern."""
import re

PATTERN = re.compile(r"^(ops|fin|hr|sales|it)-[a-z0-9]+(-[a-z0-9]+)*$")

def bad(names):
    return [n for n in names if not PATTERN.match(n)]

if __name__ == "__main__":
    print(bad(["ops-shift-swap", "tracker2 final", "fin-rate-lookup-test"]))
