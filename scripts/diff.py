"""diff.py - what appeared and disappeared between two inventory exports."""
def diff(old, new):
    """old, new: {address: row}"""
    return {"new": sorted(new.keys() - old.keys()),
            "gone": sorted(old.keys() - new.keys()),
            "access_changed": sorted(a for a in new.keys() & old.keys()
                                     if new[a]["access"] != old[a]["access"])}

if __name__ == "__main__":
    print(diff({"a": {"access": "company"}}, {"a": {"access": "public"},
                                              "b": {"access": "company"}}))
