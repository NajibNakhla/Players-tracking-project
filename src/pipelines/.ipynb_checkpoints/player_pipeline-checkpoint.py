from src.api.get_puuid import get_puuid
from src.api.get_match_history import get_match_history
from src.api.get_match_details import get_match_details
from src.processing.process_multiple_matches import process_multiple_matches

import pandas as pd
import os
import time
from tqdm import tqdm

def run_player_pipeline(region: str, game_name: str, tag_line: str, max_matches: int = 1000, save: bool = True) -> pd.DataFrame:
    """
    Full end-to-end pipeline to fetch and process data for a specific player.

    Args:
        region (str): Riot API region (e.g., 'europe')
        game_name (str): Player game name (e.g., 'Nakla')
        tag_line (str): Player tag (e.g., 'EUW')
        max_matches (int): Number of matches to fetch
        save (bool): Whether to save CSV to /data

    Returns:
        pd.DataFrame: Cleaned match-level stats
    """
    puuid = get_puuid(region, game_name, tag_line)
    match_ids = get_match_history(region, puuid, max_matches)

    match_datas = []
    print(f" Fetching {len(match_ids)} matches for {game_name}#{tag_line}...")

    for i, match_id in enumerate(tqdm(match_ids)):
        try:
            match_data = get_match_details(region, match_id)
            if match_data:
                match_datas.append(match_data)
        except Exception as e:
            print(f" Failed to fetch match {match_id}: {e}")
            continue

        # Respect Riot's short-term rate limit
        #time.sleep(1.1)

        # Optional: pause after 90 matches to avoid hitting 100/2min cap
       # if (i + 1) % 90 == 0:
           # print(" Sleeping 60 seconds to respect Riot long-term rate limit...")
           # time.sleep(60)

    print(f" Successfully fetched {len(match_datas)} matches.")

    # Process data
    player_stats = process_multiple_matches(match_datas, puuid)
    df = pd.DataFrame(player_stats)

    if save:
        filename = f"data/{game_name}_{tag_line}.csv"
        os.makedirs("data", exist_ok=True)
        df.to_csv(filename, index=False)
        print(f" Saved CSV to: {filename}")

    return df
