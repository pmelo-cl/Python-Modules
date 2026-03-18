from . import AggressiveStrategy, GameEngine, FantasyCardFactory


def main() -> None:
    """Demonstrate Abstract Factory + Strategy
    patterns with the corrected GameEngine."""
    print("=== DataDeck Game Engine ===")
    print()

    factory = FantasyCardFactory()
    strategy = AggressiveStrategy()

    print("Configuring Fantasy Card Game...")
    print(f"Factory: {factory.__class__.__name__}")
    print(f"Strategy: {strategy.get_strategy_name()}Strategy")

    supported = factory.get_supported_types()
    available = {
        "creatures": supported["creatures"][:2],
        "spells": supported["spells"][:1],
        "artifacts": supported["artifacts"][:1],
    }
    print(f"Available types: {available}")

    print()
    print("Simulating aggressive turn...")

    engine = GameEngine()
    engine.configure_engine(factory, strategy)

    turn_result = engine.simulate_turn()

    hand_names = turn_result["hand"]
    hand_display = ", ".join(f"{name}" for name in hand_names)
    print(f"Hand: [{hand_display}]")

    actions = turn_result["actions"]
    print()
    print("Turn execution:")
    print(f"Strategy: {strategy.get_strategy_name()}Strategy")
    print(f"Actions: {actions}")

    status = engine.get_engine_status()
    report = {
        "turns_simulated": status["turns_simulated"],
        "strategy_used": f"{status['strategy_used']}Strategy",
        "total_damage": actions["damage_dealt"],
        "cards_created": len(turn_result["hand"]),
    }
    print()
    print("Game Report:")
    print(report)

    print()
    print("Abstract Factory + Strategy Pattern: Maximum flexibility achieved!")


if __name__ == "__main__":
    main()
