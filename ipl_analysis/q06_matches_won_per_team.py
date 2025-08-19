import csv
import matplotlib.pyplot as plt


def build_wins_by_season_team(filepath):
    """
    Build counts dict:
      counts[season] -> {team: win_count}
    Also returns sorted lists for seasons and teams.
    """
    counts = {}
    teams = set()
    seasons = set()

    with open(filepath, encoding="utf-8", newline="") as fp:
        reader = csv.DictReader(fp)
        for row in reader:
            season_str = (row.get("season") or "").strip()
            if not season_str or not season_str.isdigit():
                continue
            season = int(season_str)
            seasons.add(season)

            winner = (row.get("winner") or "").strip()
            if not winner:
                # no result / tie / abandoned
                continue

            teams.add(winner)

            if season not in counts:
                counts[season] = {}

            counts[season][winner] = counts[season].get(winner, 0) + 1

    seasons_list = sorted(seasons)
    teams_list = sorted(teams)
    return counts, teams_list, seasons_list


def plot_stacked_wins(counts, teams, seasons):
    # Build per-team series aligned to seasons
    series_by_team = {}
    for team in teams:
        series = []
        for s in seasons:
            season_counts = counts.get(s, {})
            series.append(season_counts.get(team, 0))
        series_by_team[team] = series

    x_axis = list(range(len(seasons)))
    bottoms = [0] * len(seasons)

    plt.figure(figsize=(12, 7))

    for team in teams:
        y_axis = series_by_team[team]
        plt.bar(x_axis, y_axis, bottom=bottoms, label=team)
        bottoms = [b + v for b, v in zip(bottoms, y_axis)]

    plt.title("Matches Won per Team per Season (Stacked)")
    plt.xlabel("Season")
    plt.ylabel("Matches Won")
    plt.xticks(x_axis, seasons, rotation=45, ha="right")
    plt.legend(ncol=2, fontsize=9, bbox_to_anchor=(1.02, 1), loc="upper left")
    plt.tight_layout()
    plt.show()
