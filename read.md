# 🎾 Project: ATP Tennis Match Analyzer

## CS 1301 — Introduction to Python | File Handling & Math Project

---

## Overview

You have been given a real-world dataset (`atp_tennis.csv`) containing **67,460 professional ATP tennis matches** from 2000 onward. Your job is to build a **command-line Python program** that reads this file, performs calculations, and writes analysis reports to new output files — all **without using pandas, numpy, or any data science libraries**. You will rely only on Python's built-in modules: `csv`, `math`, and `os`.

This project tests your ability to **read from files, process data with loops and dictionaries, apply basic math/statistics, and write results to files**.

---

## The Dataset

Each row in `atp_tennis.csv` represents a single match with these columns:

| Column | Description | Example |
|--------|-------------|---------|
| `Tournament` | Name of the tournament | Australian Open |
| `Date` | Match date (YYYY-MM-DD) | 2005-01-17 |
| `Series` | Tournament tier | Grand Slam |
| `Court` | Indoor or Outdoor | Outdoor |
| `Surface` | Playing surface | Hard, Clay, Grass, Carpet |
| `Round` | Round of the tournament | Final, Semifinal, 1st Round |
| `Best of` | Max sets (3 or 5) | 5 |
| `Player_1` | First player name | Federer R. |
| `Player_2` | Second player name | Nadal R. |
| `Winner` | Name of the winner | Nadal R. |
| `Rank_1` | Ranking of Player 1 | 1 |
| `Rank_2` | Ranking of Player 2 | 2 |
| `Pts_1` | Ranking points of Player 1 | 8370 |
| `Pts_2` | Ranking points of Player 2 | 6400 |
| `Odd_1` | Betting odds for Player 1 | 1.55 |
| `Odd_2` | Betting odds for Player 2 | 2.40 |
| `Score` | Final match score | 6-3 4-6 6-4 |

---

## Requirements

You must implement **five functions**, each performing a specific analysis. Your program should be organized into a single file called `tennis_analyzer.py`.

---

### Function 1: `load_data(filepath)`

**Purpose:** Read the CSV file and return a list of dictionaries.

**Instructions:**
1. Open the file using Python's built-in `open()` function.
2. Use the `csv.DictReader` class to parse each row into a dictionary.
3. Return the full list of dictionaries.
4. Handle the case where the file does not exist — print a friendly error message and return an empty list.

**Return type:** `list[dict]`

**Hint:** Look up `csv.DictReader` in the Python docs. Each row becomes a dictionary where the keys are the column headers.

---

### Function 2: `player_win_percentage(matches, player_name)`

**Purpose:** Calculate and return a player's overall win percentage.

**Instructions:**
1. Loop through all matches.
2. Count how many matches the player **appeared in** (as `Player_1` or `Player_2`).
3. Count how many matches the player **won** (where `Winner` equals the player's name).
4. Calculate: `win_percentage = (wins / total_matches) * 100`
5. If the player is not found, return `-1`.

**Return type:** `float` (rounded to 2 decimal places using `round()`)

**Math concept:** Percentage calculation, division-by-zero guarding.

---

### Function 3: `surface_analysis(matches, player_name)`

**Purpose:** Break down a player's win percentage across each surface type (Hard, Clay, Grass, Carpet).

**Instructions:**
1. Create a dictionary to track `wins` and `total` matches for each surface.
2. Loop through all matches where the player appeared.
3. Group results by the `Surface` column.
4. For each surface, calculate the win percentage.
5. Return a dictionary like:
   ```python
   {
       "Hard": {"wins": 120, "total": 180, "win_pct": 66.67},
       "Clay": {"wins": 95, "total": 150, "win_pct": 63.33},
       ...
   }
   ```

**Return type:** `dict`

**Math concept:** Grouped percentage calculations, dictionary accumulation.

---

### Function 4: `upset_calculator(matches)`

**Purpose:** Find matches where the lower-ranked player (higher rank number) beat the higher-ranked player, and calculate the overall upset rate.

**Instructions:**
1. Loop through all matches.
2. Skip rows where `Rank_1` or `Rank_2` is missing or cannot be converted to an integer.
3. Determine who was the **favorite** (lower rank number = better rank) and who was the **underdog**.
4. Check if the underdog won.
5. Calculate: `upset_rate = (upsets / valid_matches) * 100`
6. Also find the **biggest upset**: the match with the largest rank difference where the underdog won.
7. Return a dictionary:
   ```python
   {
       "total_valid_matches": 50000,
       "total_upsets": 17500,
       "upset_rate": 35.00,
       "biggest_upset": {
           "winner": "Unknown Player",
           "loser": "Top Player",
           "winner_rank": 890,
           "loser_rank": 1,
           "rank_difference": 889,
           "tournament": "Wimbledon"
       }
   }
   ```

**Return type:** `dict`

**Math concept:** Integer comparison, max-finding algorithm, rate calculation, handling dirty data with `try/except`.

---

### Function 5: `write_report(matches, player_name, output_filepath)`

**Purpose:** Generate a text report file summarizing a player's career from the dataset.

**Instructions:**
1. Call your `player_win_percentage()` function to get the overall win rate.
2. Call your `surface_analysis()` function to get per-surface stats.
3. Count how many **unique tournaments** the player has participated in.
4. Find the player's **best surface** (highest win percentage, minimum 10 matches on that surface).
5. Calculate the player's **average rank** across all their matches (use whichever of `Rank_1` or `Rank_2` belongs to them). Skip non-numeric ranks. Use `math.floor()` to round down.
6. Write all results to the `output_filepath` as a neatly formatted `.txt` file.

**Expected output file format:**
```
============================================
       ATP CAREER REPORT: Federer R.
============================================

OVERALL RECORD
  Matches Played:  1382
  Matches Won:     1100
  Win Percentage:  79.59%

PERFORMANCE BY SURFACE
  Hard     —  620 / 800   (77.50%)
  Clay     —  180 / 280   (64.29%)
  Grass    —  200 / 220   (90.91%)
  Carpet   —  100 / 82    (82.00%)

CAREER HIGHLIGHTS
  Tournaments Entered:  85
  Best Surface:         Grass (90.91%)
  Average Ranking:      3

============================================
         Report generated by Python
============================================
```

7. After writing, print a confirmation message: `"Report saved to {output_filepath}"`

**Return type:** `None` (the function writes to a file)

**Math concept:** Arithmetic mean, `math.floor()`, finding a maximum from a dictionary.

---

## Main Program (`if __name__ == "__main__":`)

At the bottom of your file, write a `main` block that:

1. Calls `load_data()` to read the CSV.
2. Asks the user to input a player name (e.g., `Federer R.`).
3. Calls `player_win_percentage()` and prints the result.
4. Calls `surface_analysis()` and prints a summary.
5. Calls `upset_calculator()` and prints the upset rate + biggest upset.
6. Calls `write_report()` to save the report to a file named `{player_name}_report.txt`.

---

## Starter Code

```python
import csv
import math
import os


def load_data(filepath):
    """Read the CSV file and return a list of dictionaries."""
    # YOUR CODE HERE
    pass


def player_win_percentage(matches, player_name):
    """Calculate a player's overall win percentage."""
    # YOUR CODE HERE
    pass


def surface_analysis(matches, player_name):
    """Break down win percentage by surface type."""
    # YOUR CODE HERE
    pass


def upset_calculator(matches):
    """Find upsets and calculate the upset rate."""
    # YOUR CODE HERE
    pass


def write_report(matches, player_name, output_filepath):
    """Generate a full career report and write it to a text file."""
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    # Step 1: Load the data
    # Step 2: Get player name from input
    # Step 3: Print win percentage
    # Step 4: Print surface analysis
    # Step 5: Print upset stats
    # Step 6: Write the report file
    pass
```

---

## Grading Rubric

| Criteria | Points |
|----------|--------|
| `load_data` — correctly reads CSV, handles missing file | 15 |
| `player_win_percentage` — accurate calculation, handles unknown player | 15 |
| `surface_analysis` — correct grouping and per-surface math | 20 |
| `upset_calculator` — dirty data handling, correct upset logic, biggest upset | 20 |
| `write_report` — well-formatted output file, all stats correct | 20 |
| Code style — clear variable names, comments, no unused imports | 10 |
| **Total** | **100** |

---

## Rules

- **Allowed modules:** `csv`, `math`, `os` only. No `pandas`, `numpy`, `collections`, or other libraries.
- **No hardcoded answers.** Your code must work on any similarly-structured CSV, not just this one.
- **Test with multiple players.** Try `Federer R.`, `Nadal R.`, `Djokovic N.`, and a name that doesn't exist.

---

## Tips From Your Professor

1. **Start with `load_data`.** Everything depends on it. Print `matches[0]` to see what one row looks like as a dictionary.
2. **Print as you go.** Before writing to a file, make sure your calculations print correctly to the terminal.
3. **Watch out for dirty data.** Some `Rank` values might be empty or non-numeric. Always wrap conversions in `try/except`.
4. **String matching is exact.** `"Federer R."` is not the same as `"federer r."` — pay attention to how names appear in the data.
5. **Test `write_report` last.** It combines everything, so make sure the individual functions work first.

Good luck — and may your code have fewer faults than your favorite player's serve! 🎾
