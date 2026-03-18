from abc import ABC, abstractmethod


class GameStrategy(ABC):
    """Abstract strategy interface for game turn execution."""

    @abstractmethod
    def execute_turn(self, hand: list, battlefield: list) -> dict:
        """Execute a turn with cards in hand and the current battlefield."""
        pass

    @abstractmethod
    def get_strategy_name(self) -> str:
        """Return the name of this strategy."""
        pass

    @abstractmethod
    def prioritize_targets(self, available_targets: list) -> list:
        """Return targets sorted by priority for this strategy."""
        pass
