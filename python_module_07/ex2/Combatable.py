from abc import ABC, abstractmethod


class Combatable(ABC):
    """Abstract combat interface for cards with combat abilities."""

    @abstractmethod
    def attack(self, target) -> dict:
        """Attack a target."""
        pass

    @abstractmethod
    def defend(self, incoming_damage: int) -> dict:
        """Defend against incoming damage."""
        pass

    @abstractmethod
    def get_combat_stats(self) -> dict:
        """Return current combat statistics."""
        pass
