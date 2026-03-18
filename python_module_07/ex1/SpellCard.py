from ex0.Card import Card


class SpellCard(Card):
    """Concrete spell card - instant magical effects, one-time use."""

    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        effect_type: str,
    ) -> None:
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type
        self._used = False

    def play(self, game_state: dict) -> dict:
        """Play the spell card - consumed on use."""
        self._used = True
        effect_descriptions = {
            "damage": f"Deal {self.cost} damage to target",
            "heal": f"Restore {self.cost * 2} health",
            "buff": f"Grant +{self.cost} attack to a creature",
            "debuff": f"Reduce target attack by {self.cost}",
        }
        effect = effect_descriptions.get(
            self.effect_type, f"Apply {self.effect_type} effect"
        )
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": effect,
        }

    def get_card_info(self) -> dict:
        """Return full spell card information."""
        info = super().get_card_info()
        info["type"] = "Spell"
        info["effect_type"] = self.effect_type
        return info

    def resolve_effect(self, targets: list) -> dict:
        """Resolve the spell effect against targets."""
        return {
            "spell": self.name,
            "effect_type": self.effect_type,
            "targets": [
                t.name if hasattr(t, "name") else t for t in targets
            ],
            "resolved": True,
        }
