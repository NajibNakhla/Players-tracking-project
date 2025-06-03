import requests
from src.api.config import RIOT_API_KEY

def get_match_details(region: str, match_id: str) -> dict:
    """
    Fetches detailed match statistics for a given match ID.

    Args:
        region (str): Riot API region (e.g., "europe").
        match_id (str): Unique match ID (e.g., "EUW1_7313131872").

    Returns:
        dict: Match details (players, stats, win/loss, etc.) or empty dict if failed.
    """

    # Riot API endpoint for match details
    url = f"https://{region}.api.riotgames.com/lol/match/v5/matches/{match_id}"

    headers = {
        "X-Riot-Token": RIOT_API_KEY
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise an error if request fails

        match_data = response.json()  # Full match details
        return match_data

    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching match details for {match_id}: {e}")
        return {}
