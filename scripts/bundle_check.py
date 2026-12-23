"""bundle_check.py - downloads your page and its scripts and looks for keys.

Only for applications you own and are authorized to test.
"""
import re
import sys
import urllib.parse
import urllib.request

SUSPECT = re.compile(r"service_role|sk_live_[0-9A-Za-z]+|AKIA[0-9A-Z]{16}|"
                     r"-----BEGIN [A-Z ]*PRIVATE KEY")

def get(url):
    with urllib.request.urlopen(url, timeout=10) as r:
        return r.read(2_000_000).decode("utf-8", "replace")

def check(url):
    page = get(url)
    sources = [url] + [urllib.parse.urljoin(url, s) for s in
                       re.findall(r'<script[^>]+src="([^"]+)"', page)]
    return sorted({(s, m) for s in sources for m in SUSPECT.findall(get(s))
                   for m in [m[:12]]})

if __name__ == "__main__":
    print(check(sys.argv[1]))
