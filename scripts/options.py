"""options.py - a rough comparison of policy choices. Scores 1 to 5, your own."""
OPTIONS = {"ban": dict(visibility=1, speed=1, safety_on_paper=5, safety_in_fact=2),
           "allow all": dict(visibility=2, speed=5, safety_on_paper=1, safety_in_fact=1),
           "paved road": dict(visibility=4, speed=4, safety_on_paper=4, safety_in_fact=4)}

if __name__ == "__main__":
    for name, s in OPTIONS.items():
        print(f"{name:<11}", "  ".join(f"{k}={v}" for k, v in s.items()))
