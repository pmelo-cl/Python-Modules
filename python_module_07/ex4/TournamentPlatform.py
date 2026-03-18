from . import TournamentCard
from typing import Dict, List


class TournamentPlatform:
    """Platform for managing tournament cards and matches."""

    def __init__(self) -> None:
        self._cards: Dict[str, TournamentCard] = {}
        self._matches: List[dict] = []
        self._id_counter: Dict[str, int] = {}

    def register_card(self, card: TournamentCard) -> str:
        """Register a card and return its unique ID."""
        base = card.name.lower().split()[0]
        count = self._id_counter.get(base, 0) + 1
        self._id_counter[base] = count
        card_id = f"{base}_{count:03d}"
        self._cards[card_id] = card
        return card_id

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        """Simulate a match between two registered cards."""
        card1 = self._cards[card1_id]
        card2 = self._cards[card2_id]

        score1 = card1.attack_power + card1.calculate_rating()
        score2 = card2.attack_power + card2.calculate_rating()

        if score1 >= score2:
            winner, loser = card1, card2
            winner_id, loser_id = card1_id, card2_id
        else:
            winner, loser = card2, card1
            winner_id, loser_id = card2_id, card1_id

        winner.update_wins(1)
        loser.update_losses(1)

        result = {
            "winner": winner_id,
            "loser": loser_id,
            "winner_rating": winner.calculate_rating(),
            "loser_rating": loser.calculate_rating(),
        }
        self._matches.append(result)
        return result

    def get_leaderboard(self) -> List[dict]:
        """Return cards sorted by rating descending."""
        entries = []
        for card_id, card in self._cards.items():
            info = card.get_rank_info()
            info["id"] = card_id
            entries.append(info)
        return sorted(entries, key=lambda x: x["rating"], reverse=True)

    def generate_tournament_report(self) -> dict:
        """Generate an overall tournament report."""
        ratings = [c.calculate_rating() for c in self._cards.values()]
        avg_rating = int(sum(ratings) / len(ratings)) if ratings else 0
        return {
            "total_cards": len(self._cards),
            "matches_played": len(self._matches),
            "avg_rating": avg_rating,
            "platform_status": "active",
        }
