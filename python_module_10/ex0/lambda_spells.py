from typing import List, Dict


def artifact_sorter(artifacts: List[Dict]) -> List[Dict]:
    """Sort magical artifacts by power level (descending)."""
    return sorted(artifacts, key=lambda a: a['power'], reverse=True)


def power_filter(mages: List[Dict], min_power: int) -> List[Dict]:
    """Filter mages by minimum power level."""
    return list(filter(lambda m: m['power'] >= min_power, mages))


def spell_transformer(spells: List[str]) -> List[str]:
    """Transform spell names by adding '* ' prefix and ' *' suffix."""
    return list(map(lambda s: f"* {s} *", spells))


def mage_stats(mages: List[Dict]) -> Dict:
    """Calculate power statistics for a list of mages."""
    max_power = max(mages, key=lambda m: m['power'])['power']
    min_power = min(mages, key=lambda m: m['power'])['power']
    avg_power = round(
        sum(map(lambda m: m['power'], mages)) / len(mages), 2
    )
    return {
        'max_power': max_power,
        'min_power': min_power,
        'avg_power': avg_power
    }


if __name__ == "__main__":
    artifacts = [
        {'name': 'Crystal Orb', 'power': 85, 'type': 'orb'},
        {'name': 'Fire Staff', 'power': 92, 'type': 'staff'},
        {'name': 'Shadow Cloak', 'power': 70, 'type': 'armor'},
    ]

    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts)
    print(
        f"{sorted_artifacts[0]['name']} "
        f"({sorted_artifacts[0]['power']} power)"
        f" comes before"
        f" {sorted_artifacts[1]['name']}"
        f" ({sorted_artifacts[1]['power']} power)"
    )

    mages = [
        {'name': 'Alex', 'power': 80, 'element': 'fire'},
        {'name': 'Jordan', 'power': 45, 'element': 'ice'},
        {'name': 'Riley', 'power': 95, 'element': 'lightning'},
        {'name': 'Morgan', 'power': 30, 'element': 'earth'},
    ]

    print("\nTesting spell transformer...")
    spells = ["fireball", "heal", "shield"]
    transformed = spell_transformer(spells)
    print(" ".join(transformed))

    print("\nTesting mage stats...")
    stats = mage_stats(mages)
    print(f"Max: {stats['max_power']}, "
          f"Min: {stats['min_power']}, Avg: {stats['avg_power']}")
