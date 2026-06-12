# 🎾 ATP Tennis Match Analyzer

A command-line Python program that analyzes real-world ATP professional tennis
matches (2000–2026) from a structured CSV dataset. Built without any external
data-science libraries — only the Python standard library.

---

## Features

- **Player win percentage** — overall win rate for any player in the dataset
- **Surface breakdown** — per-surface win/loss stats across Hard, Clay, Grass, and Carpet courts
- **Upset detection** — finds every match where a lower-ranked (higher rank-number) player beat a higher-ranked opponent, computes the overall upset rate, and surfaces the single biggest upset by rank gap
- **Career highlights** — tournaments entered, best surface, and most recent ranking
- **Report generation** — writes a formatted `.txt` career report for any player

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| `csv` | Dataset parsing (`csv.DictReader`) |
| `os` | Imported for file handling |
| `math` | Imported but **not currently used** (reserved) |

> No `pandas`, `numpy`, or other third-party libraries are used — only the standard library.

---

## Project Structure

```
Python_Tennis_CSV_Project/
├── tennis_analyzer.py   # Main program
├── atp_tennis.csv       # Dataset (read at startup)
└── outputfile.txt       # Generated career report (written by a run)
```

---

## Functions

### `load_data(filepath)`
Reads the CSV with `csv.DictReader` and returns a `list` of `dict` rows. If the
file is missing it prints `File does not exist` and **returns `None`** (it does not
return an empty list), so callers should not assume a list on failure.

### `player_win_percentage(matches, player_name)`
Counts a player's match appearances and wins and returns a formatted multi-line
string (`Matches Played`, `Matches Won`, `Win Percentage`).

> **Matching is case-insensitive *substring* matching**, not exact matching. The
> query is lower-cased and checked with `name in Player_1/Player_2`. A short query
> can therefore match multiple distinct players (e.g. `"sander"` would match both
> `"Sandgren T."`-style names if they shared a substring), so prefer the full
> `"Lastname I."` form used in the dataset.

### `surface_analysis(matches, player_name)`
Groups a player's matches by surface and returns a dict keyed by `Hard`, `Clay`,
`Grass`, `Carpet`, each holding `wins`, `total`, and `win_pct`. `win_pct` is
`None` when the player has no matches on that surface (so the report can show
`(None%)`).

### `upset_calculator(matches)`
Scans all matches for upsets (the higher rank-number player winning), skipping rows
whose rank fields are missing or non-numeric (via `try/except`) and skipping ties.
Returns a dict with these **exact keys** (spelled as in the code):

| Key | Meaning |
|---|---|
| `total_valid_matches` | matches with two usable, unequal ranks |
| `total_upset` | number of upsets found |
| `upset_rate` | upsets ÷ valid matches × 100, rounded to 2 dp |
| `biggest_update` | detail record of the largest-rank-gap upset (note: key is `biggest_update`, not `biggest_upset`) |

### `get_latest_rank(matches, player_name)`
Collects the player's positive rank values in dataset order and returns the **last
one seen** — i.e. the most recent rank, not an average.

### `get_total_tournament(matches, player_name)`
Counts unique tournaments entered by collecting `(tournament, year)` pairs from the
player's `1st Round` rows (`year` is the first four characters of `Date`).

### `get_best_surface(surface_data)`
Returns the surface with the highest `win_pct` from a `surface_analysis` result,
skipping surfaces whose `win_pct` is `None`.

### `write_report(matches, player_name, output_filepath)`
Aggregates the stats above and writes a formatted career report to
`output_filepath`. When run as a script, the entry point passes `outputfile.txt`.

---

## Sample Output

```
============================================
ATP CAREER REPORT: Federer R.
============================================

OVERALL RECORD
  Matches Played: 3
  Matches Won: 1
  Win Percentage: 33.33%

PERFORMANCE BY SURFACE
  Hard    - 0 / 1 (0.0%)
  Clay    - 0 / 1 (0.0%)
  Grass   - 1 / 1 (100.0%)
  Carpet  - 0 / 0 (None%)

CAREER HIGHLIGHT
  Tournament Entered: 2
  Best Surface:       Grass (100.0%)
  Average Ranking:    3
```

> **Note on "Average Ranking":** despite the label, this line currently shows the
> player's **most recent** rank (the value from `get_latest_rank`), not a computed
> average. See *Known Limitations*.

---

## How to Run

```bash
# Run the program (expects atp_tennis.csv next to the script)
python tennis_analyzer.py
```

You'll be prompted for a player name (e.g. `Federer R.`, `Shelton B.`, `Nadal R.`).
The program prints stats to the terminal and writes the report to **`outputfile.txt`**
in the working directory.

---

## Dataset

- **Source:** Real ATP match data
- **Range:** 2000 – 2026
- **Columns used:** `Tournament`, `Date`, `Surface`, `Round`, `Player_1`, `Player_2`, `Winner`, `Rank_1`, `Rank_2`

Rank fields may contain `-1` sentinels or blanks; `upset_calculator` and
`get_latest_rank` guard against these with `try/except` and a positivity check.

---

## Known Limitations

These are real behaviors of the current code, documented here so the README stays
honest. They are candidates for a future fix:

1. **`get_latest_rank` is labeled "Average Ranking"** in the report output, but it
   returns the latest rank, not an average.
2. **Substring name matching** (`name in Player_1`) can over-match short queries;
   use full `"Lastname I."` names.
3. **No guard for an unknown player.** `player_win_percentage` divides by the match
   count, so a player who appears in zero matches raises `ZeroDivisionError`.
4. **`get_latest_rank` on a player with no valid ranks** raises `IndexError`
   (`ranks[-1]` on an empty list).
5. **`upset_calculator` return keys** are spelled `total_upset` and `biggest_update`
   (singular / typo); kept as-is here for accuracy.

---

## Tests

A pytest suite (`test_tennis_analyzer.py`) pins each documented behavior — including
the substring-matching and "Average Ranking" quirks — against a small synthetic
fixture (`test_data.csv`).

```bash
pytest -v
```

```
10 passed
```
