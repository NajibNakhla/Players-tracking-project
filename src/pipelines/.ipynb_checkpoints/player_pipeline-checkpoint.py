from src.processing.process_multiple_matches import process_multiple_matches
from src.utils.fetch_shared_data import fetch_puuid_and_match_ids, fetch_match_and_timeline_data
import pandas as pd
import os

def run_player_pipeline(puuid, match_ids, region, game_name, tag_line, max_matches=1000, save=True):
    match_datas, _ = fetch_match_and_timeline_data(region, match_ids, include_details=True, include_timeline=False)

    player_stats = process_multiple_matches(match_datas, puuid)
    df = pd.DataFrame(player_stats)

    if save:
        os.makedirs("data", exist_ok=True)
        filename = f"data/{game_name}_{tag_line}.csv"
        df.to_csv(filename, index=False)
        print(f" Saved match stats to: {filename}")

    return df
