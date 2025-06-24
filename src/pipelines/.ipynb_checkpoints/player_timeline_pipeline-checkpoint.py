from src.processing.process_multiple_timelines import process_multiple_timelines
from src.utils.fetch_shared_data import fetch_puuid_and_match_ids, fetch_match_and_timeline_data
import pandas as pd
import os

def run_player_timeline_pipeline(puuid, match_ids,region, game_name, tag_line, max_matches=1000, save=True):
    _, timeline_datas = fetch_match_and_timeline_data(region, match_ids, include_details=False, include_timeline=True)

    metrics_list, positions_list, wards_list = process_multiple_timelines(timeline_datas, puuid)

    if save:
        folder = f"data/{game_name}_{tag_line}"
        os.makedirs(folder, exist_ok=True)

        pd.DataFrame(metrics_list).to_csv(f"{folder}/{game_name}_{tag_line}_metrics.csv", index=False)
        pd.DataFrame(positions_list).to_csv(f"{folder}/{game_name}_{tag_line}_positions.csv", index=False)
        pd.DataFrame(wards_list).to_csv(f"{folder}/{game_name}_{tag_line}_wards.csv", index=False)

        print(f" Timeline data saved to folder: {folder}/")

    return metrics_list, positions_list, wards_list
