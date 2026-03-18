from ex0.Card import Card
from ex2.Combatable import Combatable
from .Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):

    BASE_RATING = 1000

    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        attack: int,
        defense: int,
        rating: int = 1000,
    ) -> None:
        Card.__init__(self, name, cost, rarity)
        self.attack_power = attack
        self.defense_power = defense
        self._rating = rating
        self._wins = 0
        self._losses = 0

    def play(self, game_state: dict) -> dict:
        """Play the tournament card onto the battlefield."""
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Tournament card enters battlefield",
        }

    def get_card_info(self) -> dict:
        """Return full tournament card information."""
        info = super().get_card_info()
        info["type"] = "TournamentCard"
        info["attack"] = self.attack_power
        info["defense"] = self.defense_power
        info["rating"] = self._rating
        return info

    def attack(self, target) -> dict:
        """Attack a target in combat."""
        return {
            "attacker": self.name,
            "target": target.name if hasattr(target, "name") else target,
            "damage": self.attack_power,
            "combat_type": "tournament",
        }

    def defend(self, incoming_damage: int) -> dict:
        """Defend against incoming damage."""
        blocked = min(self.defense_power, incoming_damage)
        taken = incoming_damage - blocked
        return {
            "defender": self.name,
            "damage_taken": taken,
            "damage_blocked": blocked,
            "still_alive": taken < 10,
        }

    def get_combat_stats(self) -> dict:
        """Return current combat statistics."""
        return {
            "attack": self.attack_power,
            "defense": self.defense_power,
        }

    def calculate_rating(self) -> int:
        """Calculate rating based on wins and losses."""
        return self._rating

    def update_wins(self, wins: int) -> None:
        """Update wins and adjust rating upward."""
        self._wins += wins
        self._rating += wins * 16

    def update_losses(self, losses: int) -> None:
        """Update losses and adjust rating downward."""
        self._losses += losses
        self._rating = max(0, self._rating - losses * 16)

    def get_rank_info(self) -> dict:
        """Return ranking information."""
        return {
            "name": self.name,
            "rating": self._rating,
            "wins": self._wins,
            "losses": self._losses,
            "record": f"{self._wins}-{self._losses}",
        }

    def get_tournament_stats(self) -> dict:
        """Return full tournament statistics."""
        return {
            "name": self.name,
            "interfaces": ["Card", "Combatable", "Rankable"],
            "rating": self._rating,
            "record": f"{self._wins}-{self._losses}",
            "combat_stats": self.get_combat_stats(),
        }
