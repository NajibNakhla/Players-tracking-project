def process_match_data(match_data: dict) -> list:
    """
    Extracts key stats for each player from raw match data.

    Args:
        match_data (dict): Raw match data from Riot API.

    Returns:
        list: A list of dictionaries, each containing player stats.
    """

    # Extract match info
    game_duration = match_data.get("info", {}).get("gameDuration", 0)
    game_mode = match_data.get("info", {}).get("gameMode", "Unknown")

    players_stats = []  # Store all player data

    # Loop through all 10 players
    for player in match_data.get("info", {}).get("participants", []):
        player_data = {
            "summonerName": player.get("summonerName", "Unknown"),
            "puuid": player.get("puuid", "N/A"),
            "champion": player.get("championName", "Unknown"),
            "teamId": player.get("teamId", 0),
            "win": player.get("win", False),
            "kills": player.get("kills", 0),
            "deaths": player.get("deaths", 0),
            "assists": player.get("assists", 0),
            "goldEarned": player.get("goldEarned", 0),
            "cs": player.get("totalMinionsKilled", 0),
            "visionScore": player.get("visionScore", 0),
            "damageDealt": player.get("totalDamageDealtToChampions", 0),
            "damageTaken": player.get("totalDamageTaken", 0),
            "gameDuration": game_duration,
            "gameMode": game_mode,
        }
        players_stats.append(player_data)

    return players_stats
