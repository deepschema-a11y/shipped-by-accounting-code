"""agent_check.py - flags the risky combination."""
def check(agent):
    private = agent.get("reads_private")
    outside = agent.get("reads_outside_text")
    send = agent.get("can_send")
    if private and outside and send and not agent.get("person_approves"):
        return "redesign"
    if send and not agent.get("person_approves"):
        return "review"
    return "ok"

if __name__ == "__main__":
    print(check({"reads_private": True, "reads_outside_text": True, "can_send": True}))
