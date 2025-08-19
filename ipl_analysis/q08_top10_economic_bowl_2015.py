import csv

# 8. Top 10 economical bowlers in the year 2015 Plot a bar chart.


def get_match_id_season(matches_csv, season):
    match_id = set()
    with open(matches_csv, "r", encoding="utf-8", newline="") as fp:
        reader = csv.DictReader(fp)
        for row in reader:
            if season in row["season"]:
                id = (row.get("id") or "0").strip()
                match_id.add(int(id))
    return match_id


def get_match_id_season(matches_csv, season):
    """
    Return a set of match IDs for the exact season (e.g., "2015").
    """
    match_ids = set()
    with open(matches_csv, "r", encoding="utf-8", newline="") as fp:
        reader = csv.DictReader(fp)
        for row in reader:
            season_str = (row.get("season") or "").strip()
            match_id_str = (row.get("id") or "").strip()
            if season_str == str(season) and match_id_str.isdigit():
                match_ids.add(int(match_id_str))
    return match_ids


def top10_economical_bowlers_2015(deliveries_csv, match_ids_2015):
    """
    Compute economy = runs_conceded / overs for each bowler in 2015.
    runs_conceded = batsman_runs + wide_runs + noball_runs
    legal balls = deliveries where wide_runs == 0 and noball_runs == 0
    Returns a list of (bowler, economy) sorted ascending, top 10.
    """
    totals = {}  # bowler -> {"runs": int, "balls": int}
    with open(deliveries_csv, "r", encoding="utf-8", newline="") as fp:
        reader = csv.DictReader(fp)
        for row in reader:
            # filter to 2015 matches
            mid_str = (row.get("match_id") or "").strip()

            if int(mid_str) not in match_ids_2015:
                continue

            bowler = (row.get("bowler") or "").strip()

            if not bowler:
                continue

            # safe int parsing with defaults
            def to_int(s, default=0):
                s = (s or "").strip()
                return int(s) if s.isdigit() else default

            batsman_runs = to_int(row.get("batsman_runs"))
            wide_runs = to_int(row.get("wide_runs"))
            noball_runs = to_int(row.get("noball_runs"))
            # byes/leg-byes are not charged to the bowler, so not included in runs_conceded
            # bye_runs = to_int(row.get("bye_runs"))
            # legbye_runs = to_int(row.get("legbye_runs"))

            runs_conceded = batsman_runs + wide_runs + noball_runs
            legal_ball = wide_runs == 0 and noball_runs == 0

            if bowler not in totals:
                totals[bowler] = {"runs": 0, "balls": 0}

            totals[bowler]["runs"] += runs_conceded
            if legal_ball:
                totals[bowler]["balls"] += 1

    # compute economy and rank
    economies = []
    for bowler, agg in totals.items():
        balls = agg["balls"]
        if balls == 0:
            continue
        overs = balls / 6.0
        if overs == 0:
            continue
        economy = agg["runs"] / overs
        economies.append((bowler, economy))
        # sort by economy ascending and take top 10
    economies.sort(key=lambda kv: (kv[1], kv))

    return economies[:10]
