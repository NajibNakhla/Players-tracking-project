import unittest
from src.api.get_puuid import get_puuid
from src.api.get_match_history import get_match_history
from src.api.get_match_details import get_match_details
from src.api.get_match_timeline import get_match_timeline  
from src.processing.process_match_data import process_match_data
from src.processing.process_multiple_matches import process_multiple_matches  
from src.processing.process_match_timeline_data import process_match_timeline
from src.processing.process_multiple_timelines import process_multiple_timelines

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
        print(f" PUUID: {puuid}")

    def test_get_match_history(self):
        """Test if we can fetch a list of match IDs"""
        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        match_ids = get_match_history(self.region, puuid, max_matches= 1)
        self.assertIsInstance(match_ids, list)
        self.assertGreater(len(match_ids), 0)
        print(f" Match IDs: {match_ids}")

    def test_get_match_details(self):
        """Test if we can fetch match details"""
        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        match_ids = get_match_history(self.region, puuid, max_matches= 1)
        match_data = get_match_details(self.region, match_ids[0])
        self.assertIsInstance(match_data, dict)
        print(f" Match Data: {match_data['metadata']['matchId']}")

    def test_get_match_timeline(self):  #  New Test
        """Test if we can fetch match timeline data"""
        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        match_ids = get_match_history(self.region, puuid, max_matches= 1)
        timeline_data = get_match_timeline(self.region, match_ids[0])
        self.assertIsInstance(timeline_data, dict)
        self.assertGreater(len(timeline_data.get("info", {}).get("frames", [])), 0)
        print(f" Timeline Frames Count: {len(timeline_data.get('info', {}).get('frames', []))}")

    def test_process_match_data(self):
        """Test if we can extract player stats from match data"""
        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        match_ids = get_match_history(self.region, puuid, max_matches= 1)
        match_data = get_match_details(self.region, match_ids[0])
    
        # Updated call: pass puuid
        player_stats = process_match_data(match_data, target_puuid=puuid)

        # Updated assertions
        self.assertIsInstance(player_stats, dict)
        self.assertGreater(len(player_stats), 0)
        print(f"  Stats Extracted: {player_stats}")

    def test_process_matches_data(self):
        """Test if we can process multiple matches and extract player stats"""
        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        match_ids = get_match_history(self.region, puuid, max_matches= 1)

        # Fetch all match details first
        match_datas = []
        for match_id in match_ids:
            match_data = get_match_details(self.region, match_id)
            if match_data:
                match_datas.append(match_data)

        # Now process all matches
        results = process_multiple_matches(match_datas, puuid)

        self.assertIsInstance(results, list)
        self.assertGreater(len(results), 0)
        self.assertIsInstance(results[0], dict)
        print(f" Processed {len(results)} matches. Example: {results[0]['championName']} | KDA: {results[0]['kills']}/{results[0]['deaths']}/{results[0]['assists']}")

    def test_process_match_timeline(self):
        """Test if we can extract timeline-based data from a match"""
        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        match_ids = get_match_history(self.region, puuid, max_matches= 3)
    
        match_id = match_ids[1]
        timeline = get_match_timeline(self.region, match_id)
        match_data = get_match_details(self.region, match_id)

        # Format metadata for participantId lookup
        metadata = {
            "matchId": match_id,
            "participants": match_data.get("info", {}).get("participants", [])
            }

        metrics, positions, wards = process_match_timeline(timeline, metadata, puuid)

        self.assertIsInstance(metrics, dict)
        self.assertGreater(len(metrics), 0)
        self.assertIsInstance(positions, list)
        self.assertTrue(all("x" in pos and "y" in pos for pos in positions))
        self.assertIsInstance(wards, list)
        print(f" Timeline metrics keys: {list(metrics.keys())[:5]}")
        print(f" Positions tracked: {len(positions)} mins")
        print(f" Wards placed: {len(wards)}")
        import pandas as pd

        # Save metrics (flat dict) to 1-row CSV
        pd.DataFrame([metrics]).to_csv("data/timeline_metrics.csv", index=False)

        # Save position per minute to CSV
        pd.DataFrame(positions).to_csv("data/player_positions.csv", index=False)

        # Save ward placements to CSV
        pd.DataFrame(wards).to_csv("data/ward_placements.csv", index=False)

        print(" Exported timeline_metrics.csv, player_positions.csv, ward_placements.csv")
        print(match_id)

    def test_process_multiple_timelines(self):
        """Test if we can process multiple timelines and extract timeline-based data"""
    

        puuid = get_puuid(self.region, self.game_name, self.tag_line)
        match_ids = get_match_history(self.region, puuid, max_matches=3)

        timeline_list = []
        metadata_list = []

        for match_id in match_ids:
            timeline = get_match_timeline(self.region, match_id)
            match_data = get_match_details(self.region, match_id)

            if timeline and match_data:
                timeline_list.append(timeline)

                # Create reduced metadata (used for puuid ↔ participantId)
                metadata = {
                    "matchId": match_id,
                    "participants": match_data.get("info", {}).get("participants", [])
                }
                metadata_list.append(metadata)

        # Process them
        metrics_list, positions_list, wards_list = process_multiple_timelines(
        timeline_list, metadata_list, puuid
        )

        #  Assertions
        self.assertIsInstance(metrics_list, list)
        self.assertGreater(len(metrics_list), 0)
        self.assertTrue(all(isinstance(m, dict) for m in metrics_list))

        self.assertIsInstance(positions_list, list)
        self.assertTrue(all("x" in pos and "y" in pos for pos in positions_list))

        self.assertIsInstance(wards_list, list)

        print(f" Matches Processed: {len(metrics_list)}")
        print(f" Positions collected: {len(positions_list)}")
        print(f"  Wards placed: {len(wards_list)}")




if __name__ == "__main__":
    unittest.main()
