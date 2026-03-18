from . import TournamentCard, TournamentPlatform


def main() -> None:
    """Demonstrate advanced interface composition
    in the tournament platform."""
    print("=== DataDeck Tournament Platform ===")
    print()
    print("Registering Tournament Cards...")

    platform = TournamentPlatform()

    fire_dragon = TournamentCard(
        name="Fire Dragon",
        cost=5,
        rarity="Legendary",
        attack=7,
        defense=3,
        rating=1200,
    )
    ice_wizard = TournamentCard(
        name="Ice Wizard",
        cost=4,
        rarity="Rare",
        attack=3,
        defense=4,
        rating=1150,
    )

    dragon_id = platform.register_card(fire_dragon)
    print(f"{fire_dragon.name} (ID: {dragon_id}):")
    stats = fire_dragon.get_tournament_stats()
    print(f"- Interfaces: {stats['interfaces']}")
    print(f"- Rating: {fire_dragon.calculate_rating()}")
    rank = fire_dragon.get_rank_info()
    print(f"- Record: {rank['record']}")

    print()
    wizard_id = platform.register_card(ice_wizard)
    print(f"{ice_wizard.name} (ID: {wizard_id}):")
    stats = ice_wizard.get_tournament_stats()
    print(f"- Interfaces: {stats['interfaces']}")
    print(f"- Rating: {ice_wizard.calculate_rating()}")
    rank = ice_wizard.get_rank_info()
    print(f"- Record: {rank['record']}")

    print()
    print("Creating tournament match...")
    result = platform.create_match(dragon_id, wizard_id)
    print(f"Match result: {result}")

    print()
    print("Tournament Leaderboard:")
    leaderboard = platform.get_leaderboard()
    for position, entry in enumerate(leaderboard, start=1):
        name = platform._cards[entry["id"]].name
        print(
            f"{position}. {name} - Rating: {entry['rating']} "
            f"({entry['wins']}-{entry['losses']})"
        )

    print()
    print("Platform Report:")
    print(platform.generate_tournament_report())

    print()
    print("=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    main()
