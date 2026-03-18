def main():
    """Run the Game Analytics Dashboard demonstration."""
    print("=== Game Analytics Dashboard ===")

    players_data = {
        "alice": {
            "score": 2300, "level": 45,
            "active": True, "achievements": 5
        },
        "bob": {
            "score": 1800, "level": 30,
            "active": True, "achievements": 3
        },
        "charlie": {
            "score": 2150, "level": 40,
            "active": True, "achievements": 7
        },
        "diana": {
            "score": 2050, "level": 38,
            "active": False, "achievements": 4
        },
    }

    all_achievements_raw = [
        "first_kill", "level_10", "boss_slayer",
        "first_kill", "level_10", "treasure_hunter",
        "boss_slayer", "speed_demon", "first_kill"
    ]

    regions_data = [
        {"player": "alice", "region": "north"},
        {"player": "bob", "region": "east"},
        {"player": "charlie", "region": "north"},
        {"player": "diana", "region": "central"},
        {"player": "eve", "region": "east"},
    ]

    print("\n=== List Comprehension Examples ===")

    high_scorers = [
        name for name, data in players_data.items()
        if data["score"] > 2000
    ]
    print(f"High scorers (>2000): {high_scorers}")

    scores_doubled = [
        data["score"] * 2
        for name, data in players_data.items()
    ]
    print(f"Scores doubled: {scores_doubled}")

    active_players = [
        name for name, data in players_data.items()
        if data["active"]
    ]
    print(f"Active players: {active_players}")

    print("\n=== Dict Comprehension Examples ===")

    player_scores = {
        name: data["score"]
        for name, data in players_data.items()
        if data["score"] > 1500
    }
    print(f"Player scores: {player_scores}")

    score_categories = {
        "high": len([
            d for d in players_data.values() if d["score"] >= 2000
        ]),
        "medium": len([
            d for d in players_data.values()
            if 1000 <= d["score"] < 2000
        ]),
        "low": len([
            d for d in players_data.values() if d["score"] < 1000
        ]),
    }
    print(f"Score categories: {score_categories}")

    achievement_counts = {
        name: data["achievements"]
        for name, data in players_data.items()
    }
    print(f"Achievement counts: {achievement_counts}")

    print("\n=== Set Comprehension Examples ===")

    unique_players = {name for name in players_data.keys()}
    print(f"Unique players: {unique_players}")

    unique_achievements = {ach for ach in all_achievements_raw}
    print(f"Unique achievements: {unique_achievements}")

    active_regions = {entry["region"] for entry in regions_data}
    print(f"Active regions: {active_regions}")

    print("\n=== Combined Analysis ===")

    total_players = len(unique_players)
    total_unique_ach = len(unique_achievements)
    all_scores = [data["score"] for data in players_data.values()]
    average_score = sum(all_scores) / len(all_scores)

    top_player = max(
        players_data.items(),
        key=lambda x: (x[1]["score"], x[1]["achievements"])
    )
    top_name = top_player[0]
    top_score = top_player[1]["score"]
    top_ach = top_player[1]["achievements"]

    print(f"Total players: {total_players}")
    print(f"Total unique achievements: {total_unique_ach}")
    print(f"Average score: {average_score}")
    print(
        f"Top performer: {top_name} "
        f"({top_score} points, {top_ach} achievements)"
    )


if __name__ == "__main__":
    main()
