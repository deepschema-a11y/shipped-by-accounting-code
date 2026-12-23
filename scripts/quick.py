"""quick.py - register a green app with four answers."""
def register(name, builder, data, access):
    if data != "none" or access != "company":
        return None
    return {"name": name, "builder": builder, "owner": builder,
            "tier": "green", "status": "registered"}

if __name__ == "__main__":
    print(register("lunch", "ana", "none", "company"))
    print(register("rates", "dana", "confidential", "company"))
