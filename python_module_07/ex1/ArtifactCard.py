from ex0.Card import Card


class ArtifactCard(Card):
    """Concrete artifact card - permanent game modifiers."""

    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        durability: int,
        effect: str,
    ) -> None:
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect

    def play(self, game_state: dict) -> dict:
        """Play the artifact card - remains in play until destroyed."""
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": self.effect,
        }

    def get_card_info(self) -> dict:
        """Return full artifact card information."""
        info = super().get_card_info()
        info["type"] = "Artifact"
        info["durability"] = self.durability
        info["effect"] = self.effect
        return info

    def activate_ability(self) -> dict:
        """Activate the artifact's ongoing ability."""
        if self.durability <= 0:
            return {
                "artifact": self.name,
                "activated": False,
                "reason": "Artifact destroyed",
            }
        self.durability -= 1
        return {
            "artifact": self.name,
            "activated": True,
            "effect": self.effect,
            "durability_remaining": self.durability,
        }
