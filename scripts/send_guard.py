"""send_guard.py - limits and allow list for outgoing mail."""
def permitted(recipients, sent_today, live, allowed_test=("example.com",),
              daily=200):
    if sent_today + len(recipients) > daily:
        return False, "daily limit"
    if not live:
        outside = [r for r in recipients if r.split("@")[-1] not in allowed_test]
        if outside:
            return False, "test mode: real address"
    return True, "ok"

if __name__ == "__main__":
    print(permitted(["a@customer.example"], 0, live=False))
    print(permitted(["a@example.com"], 0, live=False))
