import unittest
from src.api.get_puuid import get_puuid
from src.api.get_match_history import get_match_history
from src.api.get_match_details import get_match_details
from src.api.get_match_timeline import get_match_timeline  # ✅ Added
from src.processing.process_match_data import process_match_data

class TestRiotAPI(unittest.TestCase):

    def setUp(self):
        """Set up test variables"""
        self.region = "europe"
        self.game_name = "Nakla"
        self.tag_line = "EUW"

    def test_get_puuid(self):
        """Test if we can fetch a valid PUUID"""
        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        self.assertIsInstance(puuid, str)
        print(f"✅ PUUID: {puuid}")

    def test_get_match_history(self):
        """Test if we can fetch a list of match IDs"""
        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        match_ids = get_match_history(self.region, puuid, count=5)
        self.assertIsInstance(match_ids, list)
        self.assertGreater(len(match_ids), 0)
        print(f"✅ Match IDs: {match_ids}")

    def test_get_match_details(self):
        """Test if we can fetch match details"""
        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        match_ids = get_match_history(self.region, puuid, count=1)
        match_data = get_match_details(self.region, match_ids[0])
        self.assertIsInstance(match_data, dict)
        print(f"✅ Match Data: {match_data['metadata']['matchId']}")

    def test_get_match_timeline(self):  # ✅ New Test
        """Test if we can fetch match timeline data"""
        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        match_ids = get_match_history(self.region, puuid, count=1)
        timeline_data = get_match_timeline(self.region, match_ids[0])
        self.assertIsInstance(timeline_data, dict)
        self.assertGreater(len(timeline_data.get("info", {}).get("frames", [])), 0)
        print(f"✅ Timeline Frames Count: {len(timeline_data.get('info', {}).get('frames', []))}")

    def test_process_match_data(self):
        """Test if we can extract player stats from match data"""
        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        match_ids = get_match_history(self.region, puuid, count=1)
        match_data = get_match_details(self.region, match_ids[0])
        players_stats = process_match_data(match_data)
        self.assertIsInstance(players_stats, list)
        self.assertGreater(len(players_stats), 0)
        print(f"✅ First Player Stats: {players_stats[0]}")

if __name__ == "__main__":
    unittest.main()
