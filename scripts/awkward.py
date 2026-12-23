"""awkward.py - test rows that break careless code."""
ROWS = [{"name": "O'Brien", "start": "2026-12-31", "hours": 0},
        {"name": "Zoë Ångström", "start": "2027-01-01", "hours": 48},
        {"name": "", "start": "2026-02-28", "hours": -1},
        {"name": "A" * 200, "start": "2026-06-30", "hours": 1000},
        {"name": "=HYPERLINK(1)", "start": "2026-06-30", "hours": 8}]

def safe_cell(value):
    text = str(value)
    return "'" + text if text.startswith(("=", "+", "-", "@")) else text

if __name__ == "__main__":
    for r in ROWS:
        print(safe_cell(r["name"])[:30], r["start"])
