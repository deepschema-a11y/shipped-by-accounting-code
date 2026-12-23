"""minimum.py - the five checks for a small company."""
CHECKS = ["company_account", "company_login", "public_reviewed",
          "listed_with_owner", "no_real_data_in_prompts"]

def failing(app):
    return [c for c in CHECKS if not app.get(c)]

if __name__ == "__main__":
    print(failing({"company_account": True, "company_login": True}))
