def main():
    """Run the Achievement Tracker System demonstration."""
    print("=== Achievement Tracker System ===\n")

    alice = set(["first_kill", "level_10", "treasure_hunter", "speed_demon"])
    bob = set(["first_kill", "level_10", "boss_slayer", "collector"])
    charlie = set([
        "level_10", "treasure_hunter", "boss_slayer",
        "speed_demon", "perfectionist"
    ])

    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}")

    print("\n=== Achievement Analytics ===")

    all_achievements = alice.union(bob).union(charlie)
    print(f"All unique achievements: {all_achievements}")
    print(f"Total unique achievements: {len(all_achievements)}")

    common_all = alice.intersection(bob).intersection(charlie)
    print(f"\nCommon to all players: {common_all}")

    rare = set()
    for achievement in all_achievements:
        count = sum([
            achievement in alice,
            achievement in bob,
            achievement in charlie
        ])
        if count == 1:
            rare.add(achievement)
    print(f"Rare achievements (1 player): {rare}")

    alice_bob_common = alice.intersection(bob)
    alice_unique = alice.difference(bob)
    bob_unique = bob.difference(alice)

    print(f"\nAlice vs Bob common: {alice_bob_common}")
    print(f"Alice unique: {alice_unique}")
    print(f"Bob unique: {bob_unique}")


if __name__ == "__main__":
    main()
