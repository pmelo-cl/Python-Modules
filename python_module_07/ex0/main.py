from . import CreatureCard


def main() -> None:
    """Demonstrate abstract base class design with CreatureCard."""
    print("=== DataDeck Card Foundation ===")
    print()
    print("Testing Abstract Base Class Design:")

    fire_dragon = CreatureCard(
        name="Fire Dragon",
        cost=5,
        rarity="Legendary",
        attack=7,
        health=5,
    )
    goblin_warrior = CreatureCard(
        name="Goblin Warrior",
        cost=2,
        rarity="Common",
        attack=2,
        health=1,
    )

    print("CreatureCard Info:")
    print(fire_dragon.get_card_info())

    print()
    print("Playing Fire Dragon with 6 mana available:")
    print(f"Playable: {fire_dragon.is_playable(6)}")
    print(f"Play result: {fire_dragon.play({})}")

    print()
    print("Fire Dragon attacks Goblin Warrior:")
    print(f"Attack result: {fire_dragon.attack_target(goblin_warrior)}")

    print()
    print("Testing insufficient mana (3 available):")
    print(f"Playable: {fire_dragon.is_playable(3)}")

    print()
    print("Abstract pattern successfully demonstrated!")


if __name__ == "__main__":
    main()
