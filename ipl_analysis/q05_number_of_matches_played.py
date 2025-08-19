"""Number of matches played per year for all the years in IPL.
Plot a bar chart."""

import csv


def number_of_matches_played(filepath):
    """here we are opening macthes csv and caluclating number of matches
    played per year
    """
    matches_count = {}
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            season = row["season"]
            matches_count[season] = matches_count.get(row["season"], 0) + 1
        return matches_count
