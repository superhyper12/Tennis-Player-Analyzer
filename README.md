# 🎾 ATP Tennis Match Analyzer

A command-line Python program that analyzes **67,460 real-world ATP professional tennis matches** (2000–2026) from a structured CSV dataset. Built without any external data science libraries — only Python built-ins (`csv`, `math`, `os`).

---

## Features

- **Player win percentage** — overall win rate for any player in the dataset
- **Surface breakdown** — per-surface win/loss stats across Hard, Clay, Grass, and Carpet courts
- **Upset detection** — identifies every match where a lower-ranked player defeated a higher-ranked opponent, calculates the overall upset rate, and surfaces the single biggest upset in the dataset
- **Career highlights** — tournaments entered, best surface, and current ranking
- **Report generation** — writes a formatted `.txt` career report file for any player

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| `csv` | Dataset parsing |
| `math` | Statistical calculations |
| `os` | File handling |

> No pandas, numpy, or third-party libraries used.

---

## Project Structure

```
atp_tennis_analyzer/
├── tennis_analyzer.py   # Main program
├── atp_tennis.csv       # Dataset (67,460 matches, 2000–2026)
└── outputfile.txt       # Generated report (example output)
```

---

## Functions

### `load_data(filepath)`
Reads `atp_tennis.csv` using `csv.DictReader` and returns a list of dictionaries. Handles missing files gracefully with a user-friendly error message.

### `player_win_percentage(matches, player_name)`
Loops through all matches, counts appearances and wins for the given player, and returns a formatted string with matches played, matches won, and win percentage.

### `surface_analysis(matches, player_name)`
Groups a player's matches by surface type and calculates win percentage per surface. Returns a dictionary with `wins`, `total`, and `win_pct` for each of Hard, Clay, Grass, and Carpet.

### `upset_calculator(matches)`
Scans all matches to find upsets — where the lower-ranked (higher rank number) player won. Skips rows with missing or non-numeric rank data using `try/except`. Returns total valid matches, total upsets, upset rate, and a detail record of the biggest upset by rank difference.

### `get_latest_rank(matches, player_name)`
Collects all rank values for a player across their matches and returns their most recent ranking.

### `get_total_tournament(matches, player_name)`
Counts unique tournaments entered by tracking `(tournament, year)` pairs from first-round appearances.

### `get_best_surface(surface_data)`
Identifies the surface with the highest win percentage from the `surface_analysis` output.

### `write_report(matches, player_name, output_filepath)`
Aggregates all stats and writes a formatted career report to a `.txt` file.

---

## Sample Output

```
============================================
       ATP CAREER REPORT: Shelton B.
============================================

OVERALL RECORD
  Matches Played:  195
  Matches Won:     116
  Win Percentage:  59.49%

PERFORMANCE BY SURFACE
  Hard    - 87 / 138  (63.04%)
  Clay    - 17 / 34   (50.0%)
  Grass   - 12 / 23   (52.17%)
  Carpet  - 0 / 0     (None%)

CAREER HIGHLIGHTS
  Tournaments Entered:  46
  Best Surface:         Hard (63.04%)
  Average Ranking:      9
```

---

## How to Run

```bash
# Clone the repo
git clone https://github.com/yourusername/atp-tennis-analyzer.git
cd atp-tennis-analyzer

# Run the program
python tennis_analyzer.py
```

You will be prompted to enter a player name (e.g. `Federer R.`, `Shelton B.`, `Nadal R.`). The program prints stats to the terminal and saves a report to `{player_name}_report.txt`.

---

## Dataset

- **Source:** Real ATP match data
- **Range:** 2000 – April 2026
- **Size:** 67,460 matches
- **Columns:** Tournament, Date, Series, Court, Surface, Round, Player_1, Player_2, Winner, Rank_1, Rank_2, Pts_1, Pts_2, Odd_1, Odd_2, Score

---

## Key Challenges

- **Dirty data handling** — rank columns contain `-1` sentinel values and empty strings; all conversions are wrapped in `try/except`
- **Exact string matching** — player names are case-normalized with `.strip().lower()` to avoid silent misses
- **Deduplication** — tournaments are tracked as `(name, year)` set pairs to avoid counting multiple rounds as separate entries
- **No external libraries** — all grouping, aggregation, and statistics implemented manually with loops and dictionaries
