from .Card import Card


class CreatureCard(Card):
    """Concrete creature card implementation."""

    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        attack: int,
        health: int,
    ) -> None:
        if not isinstance(attack, int) or attack <= 0:
            raise ValueError("Attack must be a positive integer")
        if not isinstance(health, int) or health <= 0:
            raise ValueError("Health must be a positive integer")
        super().__init__(name, cost, rarity)
        self.attack = attack
        self.health = health

    def play(self, game_state: dict) -> dict:
        """Play the creature card onto the battlefield."""
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Creature summoned to battlefield",
        }

    def get_card_info(self) -> dict:
        """Return full creature card information."""
        info = super().get_card_info()
        info["type"] = "Creature"
        info["attack"] = self.attack
        info["health"] = self.health
        return info

    def attack_target(self, target: Card) -> dict:
        """Attack a target creature or player."""
        return {
            "attacker": self.name,
            "target": target.name if hasattr(target, "name") else target,
            "damage_dealt": self.attack,
            "combat_resolved": True,
        }
