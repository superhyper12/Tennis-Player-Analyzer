import csv
import math
import os


def load_data(filepath):
    """Read the CSV file and return a list of dictionaries."""
    # YOUR CODE HERE
    try:
        data_list = []
        with open(filepath,"r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                data_list.append(dict(row))

        return data_list
    except FileNotFoundError:
        print("File does not exist")
    


def player_win_percentage(matches, player_name):
    """Calculate a player's overall win percentage."""
    name = player_name.strip().lower()
    

    total_matches = 0
    won = 0

    for row in matches:
        p1 = row.get("Player_1", "").strip().lower()
        p2 = row.get("Player_2","").strip().lower()

        if name in p1 or name in p2:
            total_matches  += 1
            winner = row.get("Winner","").strip().lower()
            if name in winner:
                won += 1

    

    win_pct = won / total_matches * 100

    return (
        f"  Matches Played: {total_matches}\n"+
        f"  Matches Won: {won} \n"+
        f"  Win Percentage: {win_pct:.2f}%"
    )
    

    
    


def surface_analysis(matches, player_name):
    """Break down win percentage by surface type."""

    
    name = player_name.strip().lower()
    type_surfaces = ["Hard", "Clay", "Grass", "Carpet"]
    stats = {s: {"wins": 0, "total": 0,"win_pct":0} for s in type_surfaces}
    
    for row in matches:
        p1 = row.get("Player_1", "").strip().lower()
        p2 = row.get("Player_2", "").strip().lower()
        winner = row.get("Winner", "").strip().lower()
        surface = row.get("Surface", "").strip()

        if name not in p1 and name not in p2:
            continue

        for s in type_surfaces:
            if s in surface:
                stats[s]["total"] += 1
                if name in winner:
                    stats[s]["wins"] += 1
                break

    for s in type_surfaces:
        total = stats[s]["total"]
        wins = stats[s]["wins"]
        stats[s]["win_pct"] = round(wins / total * 100,2) if total > 0 else None
        
    

    return stats


    
        
def upset_calculator(matches):
    """Find upsets and calculate the upset rate."""
    # YOUR CODE HERE
    total_valid_matches = 0
    total_upsets = 0
    biggest_upset = None
    max_rank_diff = -1

    for row in matches:
        try:
            r1 = int(row.get('Rank_1'))
            r2 = int(row.get('Rank_2'))
        except (ValueError, TypeError):
            continue

        if r1 == r2:
            continue

        total_valid_matches += 1
        winner = row.get('Winner')
        p1 = row.get('Player_1')
        p2 = row.get('Player_2')

        if r1 < r2:
            favorite, fav_rank = p1, r1
            underdog, und_rank = p2, r2
        else:
            favorite,fav_rank = p2, r2
            underdog, und_rank = p1, r1

        if winner == underdog:
            total_upsets += 1
            rank_diff = und_rank - fav_rank

            if rank_diff > max_rank_diff:
                max_rank_diff = rank_diff
                biggest_upset = {
                    "winner": underdog,
                    "loser": favorite,
                    "winner_rank": und_rank,
                    "loser_rank": fav_rank,
                    "rank_difference": rank_diff,
                    "tournament": row.get('Tournament')
                }

    upset_rate = (total_upsets / total_valid_matches * 100) if total_valid_matches > 0 else 0.0

    return {
        "total_valid_matches": total_valid_matches,
        "total_upset": total_upsets,
        "upset_rate": round(upset_rate,2),
        "biggest_update": biggest_upset 
    }

def get_latest_rank(matches,player_name):
    name = player_name.strip().lower()
    ranks = []
    rank_ovr = 0

    for row in matches:

        p1 = row.get("Player_1","").strip().lower()
        p2 = row.get("Player_2","").strip().lower()


        if name in p1:
            rank = row.get("Rank_1","").strip()
        elif name in p2:
            rank = row.get("Rank_2").strip()
        else:
            continue

        try:
            r = int(rank)
            if r > 0:
                ranks.append(r)
        except (ValueError, ArithmeticError):
            continue

    return ranks[-1]


def get_total_tournament(matches,player_name):
    name = player_name.strip().lower()
    tourney_entry = set()
    
    for row in matches:
        p1 = row.get("Player_1","").strip().lower()
        p2 = row.get("Player_2","").strip().lower()

        if name not in p1 and name not in p2:
            continue

        if row.get("Round","").strip() == "1st Round":
            year = row.get("Date","")[:4]
            tournament = row.get("Tournament","").strip()
            tourney_entry.add((tournament,year))

    return len(tourney_entry)


def get_best_surface(surface_data):
    surface = ["Hard","Clay","Grass","Carpet"]
    high_pct = -1.0
    best_surface = None

    for s in surface:
        t = surface_data[s]["win_pct"]
        if t is None:
            continue
        if t > high_pct:
            high_pct = t
            best_surface = s
    return best_surface


def write_report(matches, player_name, output_filepath):
    """Generate a full career report and write it to a text file."""
    # YOUR CODE HERE
    data = player_win_percentage(matches,player_name)
    surface_data = surface_analysis(matches,player_name)
    total_entry = get_total_tournament(matches,player_name)
    avg_rank = get_latest_rank(matches,player_name)
    best_surf = get_best_surface(surface_data)
    print(best_surf)
    
        
    
    

    with open(f"{output_filepath}", "w") as fw:
        fw.write("============================================\n"+
                    f"ATP CAREER REPORT: {player_name}\n"+
                "============================================\n"+
                "\nOVERALL RECORD\n"+
                f"{data}\n"+
                "\nPERFORMANCE BY SURFACE\n"+
                f"  Hard    - {surface_data['Hard']['wins']} / {surface_data['Hard']['total']} ({surface_data['Hard']['win_pct']}%)\n"+
                f"  Clay    - {surface_data['Clay']['wins']} / {surface_data['Clay']['total']} ({surface_data['Clay']['win_pct']}%)\n"+
                f"  Grass   - {surface_data['Grass']['wins']} / {surface_data['Grass']['total']} ({surface_data['Grass']['win_pct']}%)\n"+
                f"  Carpet  - {surface_data['Carpet']['wins']} / {surface_data['Carpet']['total']} ({surface_data['Carpet']['win_pct']}%)\n"+
                "\nCAREER HIGHLIGHT\n"+
                f"  Tournament Entered: {total_entry}\n"+
                f"  Best Surface:       {best_surf} ({surface_data[best_surf]['win_pct']}%)\n"+
                f"  Average Ranking:    {avg_rank}\n"

        )
        fw.close()
    
    


if __name__ == "__main__":
    # Step 1: Load the data
    
    match = load_data("atp_tennis.csv")

    # Step 2: Get player name from input
    player = input("Enter player name (Ex: Federer R.): ")
    
    print("============================================\n"+
          f"\tATP CAREER REPORT: {player}\n"+
         "============================================\n"
    )
    
    # Step 3: Print win percentage

    data = player_win_percentage(match,player)
    print("OVERALL RECORD")
    print(data)
    print("\n")

    #Step 4: Print surface analysis
    surface_data = surface_analysis(match,player)

    print("PERFORMANCE BY SURFACE")

    print(
        f"  Hard   — {surface_data['Hard']['wins']} / {surface_data['Hard']['total']} ({surface_data['Hard']['win_pct']}%)\n"+
        f"  Clay   — {surface_data['Clay']['wins']} / {surface_data['Clay']['total']} ({surface_data['Clay']['win_pct']}%)\n"+
        f"  Grass  — {surface_data['Grass']['wins']} / {surface_data['Grass']['total']} ({surface_data['Grass']['win_pct']}%)\n"+
        f"  Carpet — {surface_data['Carpet']['wins']} / {surface_data['Carpet']['total']} ({surface_data['Carpet']['win_pct']}%)"
    )
    
    # Step 5: Print upset stats
    upset_data = upset_calculator(match)
    print(upset_data)


    # Step 6: Write the report file
    fileName = "outputfile.txt"
    write_report(match,player,fileName)
