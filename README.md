# IPL Analysis (Console App) — 2008–2017

A simple, console-based Python application that analyzes IPL (Indian Premier League) data from 2008 to 2017 and visualizes results using Matplotlib. The app reads CSV files and provides multiple options (via menu) to display insights such as total runs by team, top RCB batsmen, extra runs conceded in 2016, and more.

## Features

- Total runs scored by each team (2008–2017)
- Top 10 RCB batsmen by total runs (all seasons)
- Distinct foreign umpires by country
- Stacked chart: matches played by team per season
- Number of matches played per year
- Matches won per team per year (stacked chart)
- Extra runs conceded per team in 2016
- Top 10 economical bowlers in 2015

All results are produced from CSVs with efficient streaming (DictReader), and charts are rendered with Matplotlib.

## Project Structure

- app/
  - main.py — entry point (menu-driven console UI)
- ipl_analysis/
  - q01_total_runs.py
  - q02_rcb_batsmen.py
  - q03_foreign_umpires.py
  - q04_players_stacked_chart.py
  - q05_number_of_matches_played.py
  - q06_matches_won_per_team.py
  - q07_extra_runs_per_team_2016.py
  - q08_top10_economic_bowl_2015.py
  - plots.py — common plotting helpers
  - loaders.py (optional)
- data/
  - deliveries.csv
  - matches.csv
  - umpire_country.csv
- requirements.txt
- requirements-dev.txt (optional: lint/format tools)
- README.md
- .gitignore

Note: Data files are not committed. Place CSVs under data/.

## Prerequisites

- Python 3.10+ (recommended for match/case syntax used in the menu)
- A virtual environment (recommended)

## Setup

1) Clone the repository and navigate to the project root.

2) Create and activate a virtual environment:
- macOS/Linux
  - python -m venv .venv
  - source .venv/bin/activate
- Windows
  - python -m venv .venv
  - .venv\Scripts\activate

3) Install runtime dependencies:
- pip install -r requirements.txt

4) (Optional) Install developer tools:
- pip install -r requirements-dev.txt

## Data Files

Place the following CSVs in the data/ directory:
- deliveries.csv
- matches.csv
- umpire_country.csv

These should be standard IPL datasets with fields such as:
- deliveries.csv: match_id, batting_team, bowling_team, batsman_runs, total_runs, wide_runs, noball_runs, bye_runs, legbye_runs, bowler, etc.
- matches.csv: id, season, winner, umpire1, umpire2, etc.
- umpire_country.csv: umpire, country.

Field names should match those expected by the modules. If your headers differ, adjust the code accordingly.

## Running the App

From the project root:
- python -m app.main

Follow the on-screen menu:
- Enter numbers 0–8 to choose an option.
- Charts will open in a Matplotlib window when relevant.

Menu overview:
- 0: Exit
- 1: Total runs scored by team
- 2: Top 10 RCB batsmen by total runs
- 3: Distinct foreign umpires by country
- 4: Stacked chart: matches played by team per season
- 5: Number of matches played per year
- 6: Matches won per team per year (stacked)
- 7: Extra runs conceded per team in 2016
- 8: Top 10 economical bowlers in 2015

## Code Style and Quality

- Formatted with Black
- Static analysis with Pylint
- Streaming CSV processing with DictReader
- All heavy computation happens inside the CSV reading loop to reduce memory usage
- Functions are organized as:
  - calculate(...) — pure computation
  - plot(...) — visualization
  - execute(...) — orchestrates calculate+plot (optional)

Run tooling:
- black .
- pylint app ipl_analysis

## Configuration

Paths to CSVs are defined in app/main.py. Adjust them if your data folder is in a different location.

Example:
- MATCHES_CSV = "data/matches.csv"
- DELIVERIES_CSV = "data/deliveries.csv"
- UMPIRE_COUNTRY_CSV = "data/umpire_country.csv"

## Troubleshooting

- No module named ‘matplotlib’: Ensure the virtual environment is active and requirements installed.
- Charts not showing: Some environments require an interactive backend. Try running locally or ensure plt.show() is called.
- KeyError / missing fields: Verify your CSV headers match expected names. Update field access (row.get("field")) where needed.
- Unicode issues: All file opens use encoding="utf-8". Ensure your CSVs are UTF-8 encoded.

## Contributing

- Keep functions small and testable.
- Use descriptive names and docstrings.
- Prefer calculate/plot separation.
- Submit PRs with clear descriptions.

## License

This project is for educational purposes. If redistributing, include attribution and the dataset’s original license terms where applicable.