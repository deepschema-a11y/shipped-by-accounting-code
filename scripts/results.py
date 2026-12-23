"""results.py - release only when every required test passed."""
REQUIRED = ["no_login", "other_user_read", "other_user_write", "hostile_text",
            "upload", "keys_in_page", "leaver"]

def blockers(results):
    return [t for t in REQUIRED if results.get(t) != "pass"]

if __name__ == "__main__":
    print(blockers({"no_login": "pass", "leaver": "fail"}))
