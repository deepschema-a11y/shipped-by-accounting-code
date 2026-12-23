"""coverage.py - which sources found each app, to show what each one adds."""
def only_found_by(found):
    """found: {source: set of apps}"""
    out = {}
    for name, apps in found.items():
        others = set().union(*[a for n, a in found.items() if n != name]) if len(found) > 1 else set()
        out[name] = len(apps - others)
    return out

if __name__ == "__main__":
    print(only_found_by({"amnesty": {"a", "b"}, "signin": {"b", "c"}, "dns": {"c"}}))
