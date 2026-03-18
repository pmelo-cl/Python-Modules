import random
from typing import List, Optional
from ex0.Card import Card


class Deck:
    """Deck management system - handles any card type."""

    def __init__(self) -> None:
        self._cards: List[Card] = []

    def add_card(self, card: Card) -> None:
        """Add a card to the deck."""
        self._cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        """Remove a card from the deck by name. Returns True if removed."""
        for i, card in enumerate(self._cards):
            if card.name == card_name:
                self._cards.pop(i)
                return True
        return False

    def shuffle(self) -> None:
        """Shuffle the deck randomly."""
        random.shuffle(self._cards)

    def draw_card(self) -> Optional[Card]:
        """Draw the top card from the deck."""
        if not self._cards:
            return None
        return self._cards.pop(0)

    def get_deck_stats(self) -> dict:
        """Return statistics about the current deck."""
        creatures = sum(
            1 for c in self._cards if
            c.get_card_info().get("type") == "Creature"
        )
        spells = sum(
            1 for c in self._cards if c.get_card_info().get("type") == "Spell"
        )
        artifacts = sum(
            1 for c in self._cards if
            c.get_card_info().get("type") == "Artifact"
        )
        total = len(self._cards)
        avg_cost = (
            sum(c.cost for c in self._cards) / total if total > 0 else 0.0
        )
        return {
            "total_cards": total,
            "creatures": creatures,
            "spells": spells,
            "artifacts": artifacts,
            "avg_cost": round(avg_cost, 1),
        }
