from typing import Callable, Dict


def mage_counter() -> Callable:
    """Return a closure that counts how many times it has been called."""
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> Callable:
    """Return a closure that accumulates power over time."""
    total = initial_power

    def accumulate(amount: int) -> int:
        nonlocal total
        total += amount
        return total

    return accumulate


def enchantment_factory(enchantment_type: str) -> Callable:
    """Return a function that applies the specified enchantment to an item."""
    def enchant(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"
    return enchant


def memory_vault() -> Dict[str, Callable]:
    """Return a dict with 'store' and 'recall'
     functions backed by a closure."""
    vault = {}

    def store(key: str, value) -> None:
        vault[key] = value

    def recall(key: str):
        return vault.get(key, "Memory not found")

    return {'store': store, 'recall': recall}


if __name__ == "__main__":
    print("Testing mage counter...")
    counter = mage_counter()
    print(f"Call 1: {counter()}")
    print(f"Call 2: {counter()}")
    print(f"Call 3: {counter()}")

    print("\nTesting spell accumulator...")
    acc = spell_accumulator(100)
    print(f"After +50: {acc(50)}")
    print(f"After +30: {acc(30)}")

    print("\nTesting enchantment factory...")
    flaming = enchantment_factory("Flaming")
    frozen = enchantment_factory("Frozen")
    print(flaming("Sword"))
    print(frozen("Shield"))

    print("\nTesting memory vault...")
    mv = memory_vault()
    mv['store']('spell', 'Fireball')
    print(mv['recall']('spell'))
    print(mv['recall']('unknown'))
