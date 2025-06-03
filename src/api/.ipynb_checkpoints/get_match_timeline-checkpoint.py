import requests
from src.api.config import RIOT_API_KEY

def get_match_timeline(region: str, match_id: str) -> dict:
    """
    Fetches the detailed timeline for a given match ID.

    Args:
        region (str): Riot API region (e.g., "europe").
        match_id (str): Unique match ID (e.g., "EUW1_7313131872").

    Returns:
        dict: Match timeline data or empty dict if failed.
    """

    # Riot API endpoint for match timeline
    url = f"https://{region}.api.riotgames.com/lol/match/v5/matches/{match_id}/timeline"

    headers = {
        "X-Riot-Token": RIOT_API_KEY
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise error if request fails

        timeline_data = response.json()  # Full match timeline
        return timeline_data

    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching match timeline for {match_id}: {e}")
        return {}
