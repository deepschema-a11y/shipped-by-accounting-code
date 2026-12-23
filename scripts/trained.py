"""trained.py - builders with apps who have not been trained."""
def untrained(inventory, attended):
    return sorted({a["builder"] for a in inventory} - set(attended))

if __name__ == "__main__":
    print(untrained([{"builder": "dana"}, {"builder": "kai"}], ["dana"]))
