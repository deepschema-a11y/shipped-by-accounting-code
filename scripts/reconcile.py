"""reconcile.py - compare counts with the book figure before posting."""
def differences(counts, book, tolerance=0.02):
    out = []
    for sku, counted in counts.items():
        expected = book.get(sku)
        if expected is None:
            out.append((sku, "unknown item"))
        elif abs(counted - expected) > tolerance * max(expected, 1):
            out.append((sku, counted - expected))
    return out

if __name__ == "__main__":
    print(differences({"A1": 98, "B2": 10, "C3": 1}, {"A1": 100, "B2": 40}))
