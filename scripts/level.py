"""level.py - suggests a support level."""
def level(tier, users, business_critical):
    if business_critical or tier == "red":
        return "adopted"
    if tier == "amber" or users > 10:
        return "assisted"
    return "listed"

if __name__ == "__main__":
    print(level("green", 3, False), level("amber", 8, False), level("green", 50, True))
