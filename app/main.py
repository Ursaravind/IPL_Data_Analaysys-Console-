"""
Main entry point for IPL Analysis Dashboard (2008–2017).
Run with: python -m app.main
"""

# CHANGE: group imports on separate lines and use snake_case module names consistently.
from ipl_analysis import (
    q01_total_runs,
    q02_rcb_batsmen,
    q03_foreign_umpires,
    q04_players_stacked_chart,
    q05_number_of_matches_played,
    q06_matches_won_per_team,
    q07_extra_runs_per_team_2016,
    q08_top10_economic_bowl_2015,
)
from ipl_analysis import plots

# Dataset paths (consider moving to a config/constants module)
DELIVERIES_CSV = "/home/aravindkumar/Desktop/IPL_Analysis/data/deliveries.csv"
MATCHES_CSV = "/home/aravindkumar/Desktop/IPL_Analysis/data/matches.csv"
UMPIRE_COUNTRY_CSV = "/home/aravindkumar/Desktop/IPL_Analysis/data/umpire_country.csv"


class Main:
    """Run the IPL Analysis dashboard in CLI mode."""

    # CHANGE: remove * around parameters; they were invalid Python syntax.
    def user_ui(self, deliveries_csv: str) -> None:
        """Display interactive menu and run selected analysis."""
        print("=" * 52)
        print("IPL ANALYSIS DASHBOARD : 2008 - 2017".center(52, "="))
        print(" Range: 2008–2017 ".center(52, " "))
        print("=" * 52)
        print()

        while True:
            self.show_menu()
            try:
                # CHANGE: update hint [0-8] because you have 9 options including exit.
                option = int(input("Enter your choice [0-8]: ").strip())
            except ValueError:
                print("INVALID input. Try again.")
                continue

            print()

            # CHANGE: Python match/case uses case _. Removed * and underscores around keywords.
            match option:
                case 0:
                    print("Exiting. Come soon..")
                    break
                case 1:
                    self.option_total_runs()
                case 2:
                    self.option_top10_rcb_batsmen(deliveries_csv)
                case 3:
                    self.option_foreign_umpires()
                case 4:
                    self.option_matches_stacked()
                case 5:
                    self.option_matches_per_year()
                case 6:
                    self.option_matches_won_per_team()
                case 7:
                    self.option_extra_runs_2016()
                case 8:
                    self.option_top10_econom_bowlers_2015()
                case _:
                    print("⚠️ Invalid choice. Please select between 0 and 8.")

    def show_menu(self) -> None:
        """Display the menu options."""
        print()
        print("   0) Enter 0 to EXIT")
        print("   1) Total runs scored by team")
        print("   2) Top 10 RCB batsmen by total runs (all seasons)")
        print("   3) Distinct Foreign Umpires in IPL By Country")
        print("   4) Stacked chart of matches played by team by season")
        print("   5) Number of matches played per year for all the years in IPL")
        print("   6) Number of matches won per team per year in IPL")
        print("   7) Extra runs conceded per team in the year 2016")
        print("   8) Top 10 economical bowlers in the year 2015")
        print()

    def option_total_runs(self) -> None:
        """Option 1: Total runs scored by each team."""
        print("Loading results...")
        team_runs = q01_total_runs.calculate_total_runs_by_team(DELIVERIES_CSV)
        teams = list(team_runs.keys())
        total_runs = list(team_runs.values())
        # CHANGE: remove * around keyword arguments; they were invalid.
        plots.data_plotting(
            title="Total Runs Scored BY Each Team in IPL History 2008-2017",
            x_bar=teams,
            y_bar=total_runs,
            x_label="Teams",
            y_label="Total Runs",
        )

    def option_top10_rcb_batsmen(self, deliveries_csv: str) -> None:
        """Option 2: Top 10 RCB batsmen by total runs."""
        print("Wait a moment...")
        top10 = q02_rcb_batsmen.top_rcb_batsman_by_runs(deliveries_csv, top_n=10)
        names, runs = zip(*top10) if top10 else ([], [])
        plots.data_plotting(
            title="Top 10 RCB batsman by total runs (IPL all seasons)",
            x_bar=names,
            y_bar=runs,
            x_label="Batsman",
            y_label="Runs",
        )

    def option_foreign_umpires(self) -> None:
        """Option 3: Distinct foreign umpires by country."""
        print("Give me a second...")
        data = q03_foreign_umpires.foreign_umpires_by_country(
            MATCHES_CSV, UMPIRE_COUNTRY_CSV
        )
        countries, total_umpires = zip(*data) if data else ([], [])
        plots.data_plotting(
            title="Distinct Foreign Umpires in IPL By Country",
            x_bar=countries,
            y_bar=total_umpires,
            x_label="Countries",
            y_label="Number of Umpires",
        )

    def option_matches_stacked(self) -> None:
        """Option 4: Stacked chart of matches played by team by season."""
        print("In a moment...")
        matches = q04_players_stacked_chart.read_matches(filepath=MATCHES_CSV)
        season_team_matches = q04_players_stacked_chart.calucalate(matches=matches)
        q04_players_stacked_chart.stacked_bar_plot(
            title="Matches Played by Teams per Season",
            season_team_matches=season_team_matches,
            x_label="Seasons",
            y_label="Matches Played",
        )

    def option_matches_per_year(self) -> None:
        """Option 5: Number of matches played per year."""
        print("Give me a second...")
        matches_count = q05_number_of_matches_played.number_of_matches_played(
            filepath=MATCHES_CSV
        )
        # CHANGE: ensure deterministic order by sorting by numeric season if needed.
        sorted_matches = sorted(matches_count.items(), key=lambda kv: int(kv[0]))
        years, match_count = zip(*sorted_matches) if sorted_matches else ([], [])
        plots.data_plotting(
            title="Number of matches played per year for all the years in IPL",
            x_bar=years,
            y_bar=match_count,
            x_label="Years",
            y_label="Number of matches per year",
        )

    def option_matches_won_per_team(self) -> None:
        """Option 6: Matches won per team per year."""
        print("Loading...")
        counts, teams, seasons = q06_matches_won_per_team.build_wins_by_season_team(
            MATCHES_CSV
        )
        q06_matches_won_per_team.plot_stacked_wins(
            counts=counts, teams=teams, seasons=seasons
        )

    def option_extra_runs_2016(self) -> None:
        """Option 7: Extra runs conceded per team in 2016."""
        print("Getting results...")
        match_ids = q07_extra_runs_per_team_2016.match_ids_for_season(
            MATCHES_CSV, season_year="2016"
        )
        # CHANGE: function is 'conceded', not 'concerned'; keep your module name if it uses concerned.
        extra_runs_per_team = q07_extra_runs_per_team_2016.extra_runs_concerned_2016(
            DELIVERIES_CSV, match_ids_2016=match_ids
        )
        teams = list(extra_runs_per_team.keys())
        extra_runs = list(extra_runs_per_team.values())
        plots.data_plotting(
            title="Extra Runs Conceded per Team in IPL 2016",
            x_bar=teams,
            y_bar=extra_runs,
            x_label="Team",
            y_label="Extra Runs",
        )
        print(extra_runs_per_team)

    def option_top10_econom_bowlers_2015(self) -> None:
        """Option 8: Top 10 economical bowlers in the year 2015."""
        print("Getting results...")
        match_ids = q08_top10_economic_bowl_2015.get_match_id_season(
            MATCHES_CSV, season="2015"
        )
        top10 = q08_top10_economic_bowl_2015.top10_economical_bowlers_2015(
            deliveries_csv=DELIVERIES_CSV, match_ids_2015=match_ids
        )
        names, economies = zip(*top10) if top10 else ([], [])
        plots.data_plotting(
            title="Top 10 Economical Bowlers in IPL 2015",
            x_bar=names,
            y_bar=[round(e, 2) for e in economies],
            x_label="Bowler",
            y_label="Economy Rate (runs/over)",
        )
        print(dict(zip(names, [round(e, 2) for e in economies])))


if __name__ == "__main__":
    main = Main()
    main.user_ui(DELIVERIES_CSV)
