from src.api.get_puuid import get_puuid
from src.api.get_match_history import get_match_history
from src.api.get_match_details import get_match_details
from src.api.get_match_timeline import get_match_timeline
from tqdm import tqdm
import time

def fetch_puuid_and_match_ids(region, game_name, tag_line, max_matches=1000):
    puuid = get_puuid(region, game_name, tag_line)
    match_ids = get_match_history(region, puuid, max_matches)
    return puuid, match_ids

def fetch_match_and_timeline_data(region, match_ids, include_details=True, include_timeline=True, sleep_time=1.1, retries=2):
    match_datas = []
    timeline_datas = []

    for match_id in tqdm(match_ids, desc=" Fetching match & timeline data"):
        try:
            if include_details:
                match_data = get_match_details(region, match_id)
                if match_data:
                    match_datas.append(match_data)
                else:
                    print(f" Match data missing for {match_id}")

            if include_timeline:
                timeline_data = None
                for attempt in range(retries):
                    try:
                        timeline_data = get_match_timeline(region, match_id)
                        if timeline_data:
                            frames = timeline_data.get("info", {}).get("frames", [])
                            if frames:
                                timeline_datas.append(timeline_data)
                                break  # success, break retry loop
                            else:
                                print(f" Timeline has no frames for match {match_id}")
                        else:
                            print(f" Empty timeline returned for match {match_id}")
                    except Exception as e:
                        print(f" Retry {attempt+1} failed for timeline {match_id}: {e}")
                        time.sleep(sleep_time)

            # Always pause slightly to respect Riot rate limits
            time.sleep(sleep_time)

        except Exception as e:
            print(f" Error with match {match_id}: {e}")
            continue

    return match_datas, timeline_datas
