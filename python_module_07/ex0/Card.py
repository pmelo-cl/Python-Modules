from abc import ABC, abstractmethod


class Card(ABC):
    """Abstract base class for all DataDeck cards."""

    def __init__(self, name: str, cost: int, rarity: str) -> None:
        self.name = name
        self.cost = cost
        self.rarity = rarity

    @abstractmethod
    def play(self, game_state: dict) -> dict:
        """Play the card in the current game state."""
        pass

    def get_card_info(self) -> dict:
        """Return card information as a dictionary."""
        return {
            "name": self.name,
            "cost": self.cost,
            "rarity": self.rarity,
        }

    def is_playable(self, available_mana: int) -> bool:
        """Check if the card can be played with available mana."""
        return available_mana >= self.cost
