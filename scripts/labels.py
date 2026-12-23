"""labels.py - find inputs without a label in a saved HTML page."""
import sys
from html.parser import HTMLParser

class Inputs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.inputs, self.labels = [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "label" and a.get("for"):
            self.labels.add(a["for"])
        if tag in ("input", "select", "textarea") and a.get("type") != "hidden":
            self.inputs.append(a)

    def unlabelled(self):
        return [a.get("name") or a.get("id") for a in self.inputs
                if not (a.get("aria-label") or a.get("id") in self.labels)]

if __name__ == "__main__":
    p = Inputs()
    p.feed(open(sys.argv[1], encoding="utf-8").read())
    print(p.unlabelled())
