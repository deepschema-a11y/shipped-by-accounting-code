"""fixlist.py - order findings by harm."""
ORDER = ["public access", "other users' data", "exposed key", "unsafe write"]

def rank(findings):
    return sorted(findings, key=lambda f: ORDER.index(f["kind"])
                  if f["kind"] in ORDER else len(ORDER))

if __name__ == "__main__":
    for f in rank([{"kind": "style"}, {"kind": "exposed key"}, {"kind": "public access"}]):
        print(f["kind"])
