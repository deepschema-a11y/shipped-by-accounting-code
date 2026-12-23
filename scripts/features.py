"""features.py - flag descriptions that suggest decisions about people."""
import re

FLAGS = re.compile(r"(?i)\b(rank|score|shortlist|reject|select|rate|recommend)\w*"
                   r"\b.*\b(candidate|applicant|employee|driver|customer)s?\b")

def needs_legal(description):
    return bool(FLAGS.search(description))

if __name__ == "__main__":
    print(needs_legal("Rank candidates from interview notes"))
    print(needs_legal("Collect availability"))
