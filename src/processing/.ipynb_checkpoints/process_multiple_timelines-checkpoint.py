from .process_match_timeline_data import process_match_timeline

def process_multiple_timelines(timeline_list, metadata_list, target_puuid):
    """
    Processes multiple timeline + metadata pairs for a specific player using process_match_timeline.

    Args:
        timeline_list (list): List of timeline dicts (from Riot API)
        metadata_list (list): List of metadata dicts (with matchId + participants)
        target_puuid (str): The player's PUUID to extract data for

    Returns:
        metrics_list (list of dict): Per-match timeline metrics
        all_positions (list of dict): All positional data across matches
        all_wards (list of dict): All ward placement data across matches
    """
    metrics_list = []
    all_positions = []
    all_wards = []

    for timeline_data, match_metadata in zip(timeline_list, metadata_list):
        try:
            metrics, positions, wards = process_match_timeline(timeline_data, match_metadata, target_puuid)
            if metrics:
                metrics_list.append(metrics)
                all_positions.extend(positions)
                all_wards.extend(wards)
        except Exception as e:
            print(f" Error processing timeline: {match_metadata.get('matchId', 'Unknown')} — {str(e)}")
            continue

    return metrics_list, all_positions, all_wards
