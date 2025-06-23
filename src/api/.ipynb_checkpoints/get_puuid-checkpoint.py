import requests

# Load API Key from a config file (better security)
from src.api.config import RIOT_API_KEY

def get_puuid(region: str, game_name: str, tag_line: str) -> str:
    """
    Fetches the PUUID (Player Unique ID) from Riot API using game name and tagline.
    
    Args:
        region (str): Riot API region (e.g., "europe").
        game_name (str): Player's in-game name (e.g., "Nakla").
        tag_line (str): Player's tagline (e.g., "EUW").

    Returns:
        str: PUUID if found, else an error message.
    """

    # Riot API Endpoint for fetching PUUID
    url = f"https://{region}.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{game_name}/{tag_line}"

    # Headers with Riot API Key
    headers = {
        "X-Riot-Token": RIOT_API_KEY
    }

    try:
        # Make the request
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise an error for bad responses (4xx, 5xx)

        # Extract PUUID
        data = response.json()
        return data["puuid"]

    except requests.exceptions.RequestException as e:
        print(f"Error fetching PUUID: {e}")
        return None
