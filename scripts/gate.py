"""gate.py - what a change needs before release."""
def needs(change):
    steps = ["try it on a copy"]
    if change.get("touches_access"):
        steps.append("two-user test")
    if change.get("new_data"):
        steps.append("reclassify data")
    if change.get("new_connection"):
        steps.append("review")
    return steps

if __name__ == "__main__":
    print(needs({"touches_access": True}))
