import csv

RCB = "Royal Challengers Bangalore"


def top_rcb_batsman_by_runs(filepath, top_n=10):
    runs_by_batsman = {}
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        name_key = "batsman" if "batsman" in reader.fieldnames else "non_striker"
        for row in reader:
            batting_team = (row.get("batting_team") or "").strip()
            if batting_team != RCB:
                continue
            name = (row.get(name_key) or "").strip()
            if not name:
                continue
            runs = int(row.get("batsman_runs", "0"), 0)
            runs_by_batsman[name] = runs_by_batsman.get(name, 0) + runs
    items = sorted(runs_by_batsman.items(), key=lambda x: (-x[1], x))
    return items[:top_n]
