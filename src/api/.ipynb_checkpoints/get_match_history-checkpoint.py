import requests
from src.api.config import RIOT_API_KEY

def get_match_history(region: str, puuid: str, count: int = 50) -> list:
    """
    Fetches the last 'count' ranked matches for a given player (PUUID).

    Args:
        region (str): Riot API region (e.g., "europe").
        puuid (str): Player's unique PUUID.
        count (int): Number of matches to fetch (default = 30).

    Returns:
        list: A list of match IDs.
    """

    # Riot API endpoint for match history
    url = f"https://{region}.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids"

    # Parameters (filters results)
    params = {
        "count": count,     # Number of matches to retrieve
        "type": "ranked"    # Filter only ranked games
    }

    headers = {
        "X-Riot-Token": RIOT_API_KEY
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()  # Raise an error if request fails

        match_ids = response.json()  # Returns a list of match IDs
        return match_ids

    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching match history: {e}")
        return []
