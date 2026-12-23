"""quiz.py - compare a team's tier guesses with the reviewed tier."""
ANSWERS = {"rate tracker": "red", "shift swap": "amber", "lunch poll": "green",
           "expense calculator": "amber", "carrier email agent": "red"}

def score(guesses):
    wrong = {k: (guesses.get(k), v) for k, v in ANSWERS.items() if guesses.get(k) != v}
    return len(ANSWERS) - len(wrong), wrong

if __name__ == "__main__":
    print(score({"rate tracker": "red", "shift swap": "green", "lunch poll": "green"}))
