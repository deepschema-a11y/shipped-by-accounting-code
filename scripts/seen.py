"""seen.py - separate what was observed from what was only said."""
def split(notes):
    """notes: (item, how) where how is 'seen' or 'said'."""
    return {"verify": [i for i, how in notes if how != "seen"],
            "confirmed": [i for i, how in notes if how == "seen"]}

if __name__ == "__main__":
    print(split([("login required", "seen"), ("data is encrypted", "said")]))
