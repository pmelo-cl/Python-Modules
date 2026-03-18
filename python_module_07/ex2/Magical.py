from abc import ABC, abstractmethod


class Magical(ABC):
    """Abstract magic interface for cards with magical abilities."""

    @abstractmethod
    def cast_spell(self, spell_name: str, targets: list) -> dict:
        """Cast a spell at targets."""
        pass

    @abstractmethod
    def channel_mana(self, amount: int) -> dict:
        """Channel mana to power magical abilities."""
        pass

    @abstractmethod
    def get_magic_stats(self) -> dict:
        """Return current magic statistics."""
        pass
