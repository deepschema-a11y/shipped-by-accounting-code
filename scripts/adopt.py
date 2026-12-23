"""adopt.py - a first recommendation from a short assessment."""
def recommend(a):
    if not a["code_exportable"] or a["critical_flaws"] > 2:
        return "rebuild"
    if a["tests"] == 0 or a["critical_flaws"] > 0:
        return "harden"
    return "keep"

if __name__ == "__main__":
    print(recommend({"code_exportable": True, "critical_flaws": 1, "tests": 0}))
