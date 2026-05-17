def fetch_historical_stats(player_name: str, metric: str) -> str:
    """
    Fetches historical IPL statistics for a given player.
    
    Args:
        player_name: The name of the player (e.g., "MS Dhoni", "Virat Kohli").
        metric: The specific metric to fetch (e.g., "strike_rate", "average", "wickets").
        
    Returns:
        A string describing the historical stats for the requested player and metric.
    """
    # Mock data for demonstration purposes
    stats_db = {
        "m_s_dhoni": {"strike_rate": "135.92", "average": "38.79"},
        "virat_kohli": {"strike_rate": "130.02", "average": "36.20"},
        "jasprit_bumrah": {"economy": "7.39", "wickets": "145"},
        "rashid_khan": {"economy": "6.66", "wickets": "139"},
        "ravindra_jadeja": {"economy": "7.60", "wickets": "152", "strike_rate": "128.5"}
    }
    
    formatted_name = player_name.lower().replace(" ", "_")
    
    if formatted_name in stats_db and metric.lower() in stats_db[formatted_name]:
        val = stats_db[formatted_name][metric.lower()]
        return f"{player_name}'s historical {metric} is {val}."
    else:
        # Default mock response for unknown players or metrics to keep the pipeline moving
        return f"Historical {metric} for {player_name} is around the league average (simulated)."

def fetch_live_match_data(match_id: str, query: str) -> str:
    """
    Fetches live match context, conditions, and real-time metrics.
    
    Args:
        match_id: The ID of the match (e.g., "CSK_VS_MI").
        query: What specific live data to fetch (e.g., "pitch_conditions", "dew_factor", "win_probability", "matchup_spin_vs_lhb").
        
    Returns:
        A string containing the live match data.
    """
    # Mock data for demonstration purposes
    live_data = {
        "pitch_conditions": "The pitch is slowing down. Spinners are getting significant turn and bounce.",
        "dew_factor": "Heavy dew is expected in the second innings, making it harder for spinners to grip the ball.",
        "win_probability": "Chasing team win probability is currently at 42%.",
        "matchup_spin_vs_lhb": "Left-hand batsmen have struck at 165 against left-arm orthodox spin on this ground."
    }
    
    q = query.lower().replace(" ", "_")
    if q in live_data:
        return live_data[q]
    
    return f"Live data for {query} indicates a balanced situation with slight advantage to the batting side."
