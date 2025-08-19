import csv


def match_ids_for_season(matches_csv, season_year):
    """
    Return a set of match IDs for the given season (e.g., 2016).
    """

    match_ids_2016 = set()
    with open(matches_csv, "r", encoding="utf-8", newline="") as fp:
        reader = csv.DictReader(fp)

        for row in reader:
            if season_year in row["season"]:
                match_ids_2016.add(int(row.get("id")))

        return match_ids_2016


def extra_runs_concerned_2016(deliveries, match_ids_2016):
    """
    Sum extra_runs conceded by bowling_team for the given set of match IDs (2016).
    Returns: dict {team: total_extra_runs}
    """
    with open(deliveries, encoding="utf-8", newline="") as fp:
        totals = {}
        reader = csv.DictReader(fp)
        for row in reader:
            match_id = int(row["match_id"])
            team = (row["bowling_team"] or "").strip()
            if not team:
                continue
            extras_runs_str = (row.get("extra_runs") or "0").strip()
            try:
                extra_runs = int(extras_runs_str)
            except ValueError:
                continue
            totals[team] = totals.get(team, 0) + extra_runs

    return totals
