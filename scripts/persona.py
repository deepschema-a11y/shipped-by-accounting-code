"""persona.py - a rough sorting of builders from the inventory."""
def persona(apps_built, apps_inherited, fixes_on_time):
    if apps_inherited and not apps_built:
        return "reluctant maintainer"
    if apps_built >= 5:
        return "enthusiast"
    if apps_built >= 1 and fixes_on_time >= 0.9:
        return "possible champion"
    return "fixer"

if __name__ == "__main__":
    print(persona(0, 2, 0), "|", persona(7, 0, 0.5), "|", persona(2, 0, 1.0))
