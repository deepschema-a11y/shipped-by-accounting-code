"""fallback.py - write a printable offline copy of a day's list."""
def sheet(day, rows):
    lines = [f"Shift list for {day} (offline copy)"]
    lines += [f"[ ] {r['time']}  {r['driver']}" for r in
              sorted(rows, key=lambda r: r["time"])]
    return "\n".join(lines)

if __name__ == "__main__":
    print(sheet("Monday", [{"time": "14:00", "driver": "B"},
                           {"time": "06:00", "driver": "A"}]))
