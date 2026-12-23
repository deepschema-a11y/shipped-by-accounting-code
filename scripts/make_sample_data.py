"""make_sample_data.py - writes invented CSV files for trying the scripts."""
import csv

FILES = {
    "decl.csv": [["name", "data", "public", "users"], ["rates", "confidential", "yes", "12"],
                 ["lunch", "none", "no", "30"]],
    "signins.csv": [["user", "app", "date"], ["ana", "Lovable", "2026-12-01"],
                    ["ben", "Replit", "2026-12-02"]],
    "dns.csv": [["client", "host"], ["10.0.0.5", "calder-rates.lovable.app"]],
    "grants.csv": [["app", "scopes", "users", "last_used"],
                   ["mailhelper", "Mail.ReadWrite", "2", "2026-07-01"]],
}

if __name__ == "__main__":
    for name, rows in FILES.items():
        with open(name, "w", newline="") as f:
            csv.writer(f).writerows(rows)
        print("wrote", name)
