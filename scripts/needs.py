"""needs.py - group apps by the job they do."""
from collections import defaultdict

def needs(apps, least=2):
    groups = defaultdict(list)
    for a in apps:
        groups[a["job"]].append(a["name"])
    return {j: n for j, n in sorted(groups.items(), key=lambda x: -len(x[1]))
            if len(n) >= least}

if __name__ == "__main__":
    print(needs([{"name": "ops list", "job": "tracking"},
                 {"name": "fin list", "job": "tracking"},
                 {"name": "poll", "job": "voting"}]))
