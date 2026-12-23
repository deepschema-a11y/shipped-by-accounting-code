"""story.py - a short, honest write-up of a successful build."""
def story(name, problem, hours_week, estimate_by, safeguards):
    return (f"{name}: {problem}. Users estimate {hours_week} hours saved a week "
            f"(source: {estimate_by}). Safeguards: {', '.join(safeguards)}.")

if __name__ == "__main__":
    print(story("Shift swap", "replaced a paper book", 6, "depot supervisors",
                ["company login", "row rules"]))
