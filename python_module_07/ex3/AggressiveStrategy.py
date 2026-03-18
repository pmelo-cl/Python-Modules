from .GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):
    """Aggressive strategy: play all cards, attack enemy player."""

    def execute_turn(self, hand: list, battlefield: list) -> dict:
        """Execute turn: play all cards, sum mana and damage."""
        cards_played = []
        mana_used = 0
        damage_dealt = 0

        for card in hand:
            cards_played.append(card.name)
            mana_used += card.cost
            if hasattr(card, "attack"):
                damage_dealt += card.attack
            elif hasattr(card, "effect_type"):
                damage_dealt += card.cost
            else:
                pass

        return {
            "cards_played": cards_played,
            "mana_used": mana_used,
            "targets_attacked": ["Enemy Player"],
            "damage_dealt": damage_dealt,
        }

    def get_strategy_name(self) -> str:
        return "Aggressive"

    def prioritize_targets(self, available_targets: list) -> list:
        """Prioritize targets with lowest health."""
        return sorted(available_targets, key=lambda t: t.get("health", 0))
