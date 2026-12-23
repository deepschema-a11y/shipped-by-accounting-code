"""template_check.py - does a project still contain the standing rules?"""
import pathlib
import sys

MUST = ["single sign-on", "row-level security", "secret store"]

def missing(text):
    return [m for m in MUST if m not in text.lower()]

if __name__ == "__main__":
    print(missing(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")))
