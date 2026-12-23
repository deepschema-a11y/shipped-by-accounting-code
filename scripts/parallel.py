"""parallel.py - differences between the old calculation and the new one."""
def differences(old, new, tolerance=0.005):
    """old, new: {deal: amount}"""
    keys = old.keys() | new.keys()
    return sorted((k, old.get(k), new.get(k)) for k in keys
                  if old.get(k) is None or new.get(k) is None
                  or abs(old[k] - new[k]) > tolerance)

if __name__ == "__main__":
    print(differences({"d1": 120.0, "d2": 80.0}, {"d1": 120.0, "d2": 0.0, "d3": 5.0}))
