"""authorize.py - a server-side check, deny by default."""
RULES = {"view_rates": {"finance", "sales"}, "edit_rates": {"finance"}}

def allowed(action, user_groups):
    return bool(RULES.get(action, set()) & set(user_groups))

if __name__ == "__main__":
    print(allowed("edit_rates", ["sales"]), allowed("delete_all", ["finance"]))
