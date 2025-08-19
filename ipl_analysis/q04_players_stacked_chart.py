import csv
from collections import defaultdict
import matplotlib.pyplot as plt

"""playeres stacked chart
   {
  2008: {"MI": 14, "RCB": 16, ...},
  2009: {"CSK": 15, "KKR": 14, ...},
  ...
  }
"""


def read_matches(filepath):
    matches = []

    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            matches.append(row)
    return matches


def calucalate(matches):
    """calucalating the number of sesons and teams in team1 and team2
    making a nested dictionary wich stores sesasons and team along with threi count
    """
    season_team_matches = defaultdict(lambda: defaultdict(int))
    for row in matches:
        season = row["season"]
        team1 = row["team1"]
        team2 = row["team2"]
        season_team_matches[season][team1] += 1
        season_team_matches[season][team2] += 1
    return season_team_matches


def stacked_bar_plot(title, season_team_matches, x_label, y_label):
    """plotting the stacked bar chart"""

    seasons = sorted(season_team_matches.keys())
    teams = sorted(
        {team for season in season_team_matches for team in season_team_matches[season]}
    )

    team_data = {
        team: [season_team_matches[season].get(team, 0) for season in seasons]
        for team in teams
    }
    # Plot stacked bar
    plt.figure(figsize=(14, 7))
    bottom = [0] * len(seasons)  # keep track of cumulative heights

    for team, values in team_data.items():
        plt.bar(seasons, values, bottom=bottom, label=team)
        # update bottom for stacking
        bottom = [bottom[i] + values[i] for i in range(len(values))]

    plt.title(title, fontweight="bold")
    plt.xlabel(x_label, fontsize=12)
    plt.ylabel(y_label, fontsize=12)
    plt.xticks(rotation=45)
    plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")  # push legend to the side
    plt.tight_layout()
    plt.show()
