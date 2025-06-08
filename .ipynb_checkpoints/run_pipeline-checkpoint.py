from src.pipelines.player_pipeline import run_player_pipeline

# Run the pipeline and save the data for Nakla
run_player_pipeline("europe", "Nakla", "EUW", max_matches=1000, save=True)
