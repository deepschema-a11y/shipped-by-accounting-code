"""index_filter.py - choose what may be indexed."""
def indexable(files):
    ok, excluded = [], []
    for f in files:
        good = (f.get("status") == "published" and f.get("audience") == "all staff"
                and not f["name"].lower().endswith((".xlsx", ".csv")))
        (ok if good else excluded).append(f["name"])
    return ok, excluded

if __name__ == "__main__":
    print(indexable([{"name": "leave.pdf", "status": "published", "audience": "all staff"},
                     {"name": "bands.xlsx", "status": "draft"}]))
