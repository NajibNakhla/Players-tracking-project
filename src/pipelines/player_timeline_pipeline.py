from src.api.get_puuid import get_puuid
from src.api.get_match_history import get_match_history
from src.api.get_match_details import get_match_details
from src.api.get_match_timeline import get_match_timeline
from src.processing.process_multiple_timelines import process_multiple_timelines

import pandas as pd
import os
import time
from tqdm import tqdm

def run_player_timeline_pipeline(region: str, game_name: str, tag_line: str, max_matches: int = 1000, save: bool = True):
    """
    Full end-to-end timeline pipeline to fetch and process data for a specific player.

    Args:
        region (str): Riot API region (e.g., 'europe')
        game_name (str): Player game name (e.g., 'Nakla')
        tag_line (str): Player tag (e.g., 'EUW')
        max_matches (int): Number of matches to fetch
        save (bool): Whether to save CSVs

    Returns:
        tuple: (metrics_df, positions_df, wards_df)
    """
    puuid = get_puuid(region, game_name, tag_line)
    match_ids = get_match_history(region, puuid, max_matches)

    timelines = []
    metadatas = []

    print(f"\nFetching timelines for {len(match_ids)} matches of {game_name}#{tag_line}...")

    for i, match_id in enumerate(tqdm(match_ids)):
        try:
            match_data = get_match_details(region, match_id)
            timeline_data = get_match_timeline(region, match_id)

            if match_data and timeline_data:
                timelines.append(timeline_data)
                metadatas.append({
                    "matchId": match_id,
                    "participants": match_data.get("info", {}).get("participants", [])
                })
        except Exception as e:
            print(f" Failed to fetch match {match_id}: {e}")
            continue

        #time.sleep(1.1)

    print(f"\nSuccessfully fetched {len(timelines)} timelines.")

    # Process timelines
    metrics_list, positions_list, wards_list = process_multiple_timelines(timelines, metadatas, puuid)

    metrics_df = pd.DataFrame(metrics_list)
    positions_df = pd.DataFrame(positions_list)
    wards_df = pd.DataFrame(wards_list)

    # Save to folder named after player
    if save:
        folder = f"data/{game_name}_{tag_line}"
        os.makedirs(folder, exist_ok=True)

        metrics_df.to_csv(f"{folder}/{game_name}_{tag_line}_metrics.csv", index=False)
        positions_df.to_csv(f"{folder}/{game_name}_{tag_line}_positions.csv", index=False)
        wards_df.to_csv(f"{folder}/{game_name}_{tag_line}_wards.csv", index=False)

        print(f"\n Saved timeline data to folder: {folder}")

    return metrics_df, positions_df, wards_df
