from typing import Optional, Union
from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from .CardFactory import CardFactory


class FantasyCardFactory(CardFactory):
    """Concrete factory for fantasy-themed cards."""

    _CREATURES = {
        "dragon": {
            "name": "Fire Dragon",
            "cost": 5,
            "rarity": "Legendary",
            "attack": 7,
            "health": 5,
        },
        "goblin": {
            "name": "Goblin Warrior",
            "cost": 2,
            "rarity": "Common",
            "attack": 2,
            "health": 1,
        },
        "wizard": {
            "name": "Ice Wizard",
            "cost": 4,
            "rarity": "Rare",
            "attack": 3,
            "health": 4,
        },
    }

    _SPELLS = {
        "fireball": {
            "name": "Fireball",
            "cost": 4,
            "rarity": "Uncommon",
            "effect_type": "damage",
        },
        "lightning": {
            "name": "Lightning Bolt",
            "cost": 3,
            "rarity": "Common",
            "effect_type": "damage",
        },
        "ice_shard": {
            "name": "Ice Shard",
            "cost": 2,
            "rarity": "Common",
            "effect_type": "damage",
        },
    }

    _ARTIFACTS = {
        "mana_ring": {
            "name": "Ring of Wisdom",
            "cost": 4,
            "rarity": "Rare",
            "durability": 4,
            "effect": "Permanent: Draw an extra card each turn",
        },
        "staff": {
            "name": "Staff of Elements",
            "cost": 6,
            "rarity": "Legendary",
            "durability": 7,
            "effect": "Permanent: +1 spell damage",
        },
        "crystal": {
            "name": "Mana Crystal",
            "cost": 2,
            "rarity": "Common",
            "durability": 5,
            "effect": "Permanent: +1 mana per turn",
        },
    }

    def create_creature(
        self, name_or_power: Optional[Union[str, int]] = None
    ) -> Card:
        """Create a fantasy creature card."""
        if isinstance(name_or_power, str):
            data = self._CREATURES.get(name_or_power.lower(),
                                       self._CREATURES["dragon"])
        else:
            data = self._CREATURES["dragon"]
        return CreatureCard(
            name=data["name"],
            cost=data["cost"],
            rarity=data["rarity"],
            attack=data["attack"],
            health=data["health"],
        )

    def create_spell(
        self, name_or_power: Optional[Union[str, int]] = None
    ) -> Card:
        """Create a fantasy spell card."""
        if isinstance(name_or_power, str):
            data = self._SPELLS.get(name_or_power.lower(),
                                    self._SPELLS["fireball"])
        else:
            data = self._SPELLS["fireball"]
        return SpellCard(
            name=data["name"],
            cost=data["cost"],
            rarity=data["rarity"],
            effect_type=data["effect_type"],
        )

    def create_artifact(
        self, name_or_power: Optional[Union[str, int]] = None
    ) -> Card:
        """Create a fantasy artifact card."""
        if isinstance(name_or_power, str):
            data = self._ARTIFACTS.get(name_or_power.lower(),
                                       self._ARTIFACTS["mana_ring"])
        else:
            data = self._ARTIFACTS["mana_ring"]
        return ArtifactCard(
            name=data["name"],
            cost=data["cost"],
            rarity=data["rarity"],
            durability=data["durability"],
            effect=data["effect"],
        )

    def create_themed_deck(self, size: int) -> dict:
        """Create a balanced fantasy-themed deck."""
        creatures = [self.create_creature("dragon"),
                     self.create_creature("goblin")]
        spells = [self.create_spell("fireball"),
                  self.create_spell("lightning")]
        artifacts = [self.create_artifact("mana_ring")]
        all_cards = (creatures + spells + artifacts)[:size]
        return {
            "deck": all_cards,
            "size": len(all_cards),
            "theme": "Fantasy",
        }

    def get_supported_types(self) -> dict:
        """Return all supported fantasy card types."""
        return {
            "creatures": list(self._CREATURES.keys()),
            "spells": list(self._SPELLS.keys()),
            "artifacts": list(self._ARTIFACTS.keys()),
        }
