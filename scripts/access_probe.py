"""access_probe.py - does your own app answer without a login?

Only run against applications your company owns and has authorized you to test.
"""
import sys
import urllib.request
import urllib.error

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def probe(url):
    try:
        with urllib.request.build_opener(NoRedirect).open(url, timeout=10) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code

if __name__ == "__main__":
    for url in sys.argv[1:]:
        print(probe(url), url)
