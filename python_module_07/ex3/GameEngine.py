from .GameStrategy import GameStrategy
from .CardFactory import CardFactory


class GameEngine:
    """Core game engine that uses a factory and a strategy."""

    def __init__(self) -> None:
        self._factory: CardFactory | None = None
        self._strategy: GameStrategy | None = None
        self._turn_count = 0
        self._history: list[dict] = []

    def configure_engine(self,
                         factory: CardFactory,
                         strategy: GameStrategy
                         ) -> None:
        """Set the factory and strategy to be used by the engine."""
        self._factory = factory
        self._strategy = strategy

    def simulate_turn(self) -> dict:
        """Simulate one turn: generate a hand,
        apply strategy, record result."""
        if self._factory is None or self._strategy is None:
            raise ValueError(
                "Engine not configured. Call configure_engine first."
                )

        deck_dict = self._factory.create_themed_deck(3)
        hand = deck_dict["deck"]

        actions = self._strategy.execute_turn(hand, [])

        self._turn_count += 1
        turn_record = {
            "turn": self._turn_count,
            "hand": [card.name for card in hand],
            "actions": actions,
        }
        self._history.append(turn_record)
        return turn_record

    def get_engine_status(self) -> dict:
        """Return current status of the engine."""
        return {
            "turns_simulated": self._turn_count,
            "strategy_used": self._strategy.get_strategy_name()
            if self._strategy else None,
            "factory_configured": self._factory is not None,
        }
