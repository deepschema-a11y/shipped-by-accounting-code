"""examples.py - run known cases against a calculation."""
def detention_fee(minutes, free=120, rate_per_hour=40):
    billable = max(0, minutes - free)
    return -(-billable // 60) * rate_per_hour

CASES = [(0, 0), (120, 0), (121, 40), (180, 40), (181, 80)]

if __name__ == "__main__":
    bad = [(m, want, detention_fee(m)) for m, want in CASES if detention_fee(m) != want]
    print("all cases pass" if not bad else bad)
