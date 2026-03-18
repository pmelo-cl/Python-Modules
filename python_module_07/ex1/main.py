from . import SpellCard, ArtifactCard, Deck
from ex0.CreatureCard import CreatureCard


def main() -> None:
    """Demonstrate polymorphism with Deck managing different card types."""
    print("=== DataDeck Deck Builder ===")
    print()
    print("Building deck with different card types...")

    deck = Deck()

    lightning_bolt = SpellCard(
        name="Lightning Bolt",
        cost=3,
        rarity="Common",
        effect_type="damage",
    )
    mana_crystal = ArtifactCard(
        name="Mana Crystal",
        cost=2,
        rarity="Common",
        durability=5,
        effect="Permanent: +1 mana per turn",
    )
    fire_dragon = CreatureCard(
        name="Fire Dragon",
        cost=5,
        rarity="Legendary",
        attack=7,
        health=5,
    )

    deck.add_card(lightning_bolt)
    deck.add_card(mana_crystal)
    deck.add_card(fire_dragon)

    print(f"Deck stats: {deck.get_deck_stats()}")
    print()
    print("Drawing and playing cards:")

    for _ in range(3):
        card = deck.draw_card()
        if card is None:
            break
        card_type = card.get_card_info().get("type", "Unknown")
        print()
        print(f"Drew: {card.name} ({card_type})")
        print(f"Play result: {card.play({})}")

    print()
    print("Polymorphism in action: Same interface, different card behaviors!")


if __name__ == "__main__":
    main()
