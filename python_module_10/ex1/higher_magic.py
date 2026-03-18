from typing import Callable, List


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    """Return a new function that calls both spells and returns a tuple."""
    def combined(*args, **kwargs):
        return (spell1(*args, **kwargs), spell2(*args, **kwargs))
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    """Return a new function that multiplies the base spell's result."""
    def amplified(*args, **kwargs):
        return base_spell(*args, **kwargs) * multiplier
    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    """Return a function that casts the spell only if condition is True."""
    def cast(*args, **kwargs):
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        return "Spell fizzled"
    return cast


def spell_sequence(spells: List[Callable]) -> Callable:
    """Return a function that casts all spells in order."""
    def sequence(*args, **kwargs):
        return [spell(*args, **kwargs) for spell in spells]
    return sequence


if __name__ == "__main__":
    def fireball(target: str) -> str:
        return f"Fireball hits {target}"

    def heal(target: str) -> str:
        return f"Heals {target}"

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    result = combined("Dragon")
    print(f"Combined spell result: {result[0]}, {result[1]}")

    def damage(power: int) -> int:
        return power

    print("\nTesting power amplifier...")
    mega = power_amplifier(damage, 3)
    print(f"Original: {damage(10)}, Amplified: {mega(10)}")

    print("\nTesting conditional caster...")

    def is_enemy(target):
        return target == "Dragon"
    attack = conditional_caster(is_enemy, fireball)
    print(attack("Dragon"))
    print(attack("Ally"))

    print("\nTesting spell sequence...")
    sequence = spell_sequence([fireball, heal])
    print(sequence("Dragon"))
