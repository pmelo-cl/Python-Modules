from ex0.Card import Card
from .Combatable import Combatable
from .Magical import Magical


class EliteCard(Card, Combatable, Magical):
    """Elite card combining Card, Combatable and Magical interfaces."""

    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        attack: int,
        defense: int,
        mana_pool: int,
    ) -> None:
        Card.__init__(self, name, cost, rarity)
        self.attack_power = attack
        self.defense = defense
        self.mana_pool = mana_pool
        self._total_mana = mana_pool

    def play(self, game_state: dict) -> dict:
        """Play the elite card using both combat and magic."""
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Elite card enters battlefield with combat and magic",
        }

    def get_card_info(self) -> dict:
        info = super().get_card_info()
        info["type"] = "Elite"
        info["attack"] = self.attack_power
        info["defense"] = self.defense
        info["mana_pool"] = self.mana_pool
        return info

    def attack(self, target) -> dict:
        """Attack a target using melee combat."""
        return {
            "attacker": self.name,
            "target": target.name if hasattr(target, "name") else target,
            "damage": self.attack_power,
            "combat_type": "melee",
        }

    def defend(self, incoming_damage: int) -> dict:
        """Defend against incoming damage."""
        blocked = min(self.defense, incoming_damage)
        taken = incoming_damage - blocked
        return {
            "defender": self.name,
            "damage_taken": taken,
            "damage_blocked": blocked,
            "still_alive": taken < 10,
        }

    def get_combat_stats(self) -> dict:
        return {
            "attack": self.attack_power,
            "defense": self.defense,
        }

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        """Cast a spell consuming mana."""
        mana_cost = len(targets) + 2
        self.mana_pool = max(0, self.mana_pool - mana_cost)
        return {
            "caster": self.name,
            "spell": spell_name,
            "targets": targets,
            "mana_used": mana_cost,
        }

    def channel_mana(self, amount: int) -> dict:
        """Channel additional mana."""
        self.mana_pool += amount
        self._total_mana += amount
        return {
            "channeled": amount,
            "total_mana": self.mana_pool,
        }

    def get_magic_stats(self) -> dict:
        return {
            "mana_pool": self.mana_pool,
            "total_mana": self._total_mana,
        }
