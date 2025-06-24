from src.pipelines.player_pipeline import run_player_pipeline
from src.pipelines.player_timeline_pipeline import run_player_timeline_pipeline
from src.utils.fetch_shared_data import fetch_puuid_and_match_ids, fetch_match_and_timeline_data

def run_full_pipeline(region: str, game_name: str, tag_line: str, max_matches: int = 400, save: bool = True):
    print(f" Starting full pipeline for {game_name}#{tag_line} ({max_matches} matches)")
    puuid, match_ids = fetch_puuid_and_match_ids(region, game_name, tag_line, max_matches)

    try:
        print("\n Running match-level pipeline...")
        match_df = run_player_pipeline(puuid, match_ids,region, game_name, tag_line, max_matches=max_matches, save=save)
        print(f" Match-level data collected: {len(match_df)} matches")

    except Exception as e:
        print(f" Failed during match pipeline: {e}")
        return

    try:
        print("\n Running timeline-level pipeline...")
        timeline_df, pos_df, ward_df = run_player_timeline_pipeline(puuid, match_ids,region, game_name, tag_line, max_matches=max_matches, save=save)
        print(f" Timeline data collected: {len(timeline_df)} matches")

    except Exception as e:
        print(f" Failed during timeline pipeline: {e}")
        return

    print("\n All pipelines completed successfully.")


run_full_pipeline("europe", "Nakla", "EUW", max_matches=1000, save=True)
