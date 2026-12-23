"""capacity.py - hours per month the program needs."""
def hours(new_amber, new_red, office_hours=4, admin=6):
    return new_amber * 0.75 + new_red * 6 + office_hours + admin

if __name__ == "__main__":
    print(hours(new_amber=12, new_red=1))
