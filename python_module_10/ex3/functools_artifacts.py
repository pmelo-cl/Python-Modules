import functools
import operator
from typing import Callable, Dict, List


def spell_reducer(spells: List[int], operation: str) -> int:
    """Reduce a list of spell powers using the specified operation."""
    ops = {
        'add': operator.add,
        'multiply': operator.mul,
        'max': lambda a, b: a if a > b else b,
        'min': lambda a, b: a if a < b else b,
    }
    return functools.reduce(ops[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> Dict[str, Callable]:
    """Create partial applications of base_enchantment for each element."""
    return {
        'fire_enchant': functools.partial(
            base_enchantment, power=50, element='fire'
        ),
        'ice_enchant': functools.partial(
            base_enchantment, power=50, element='ice'
        ),
        'lightning_enchant': functools.partial(
            base_enchantment, power=50, element='lightning'
        ),
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    """Return the nth Fibonacci number using memoization."""
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable:
    """Create a singledispatch spell system."""
    @functools.singledispatch
    def cast(spell):
        return f"Unknown spell type: {type(spell)}"

    @cast.register(int)
    def _(spell: int):
        return f"Damage spell dealing {spell} points"

    @cast.register(str)
    def _(spell: str):
        return f"Enchantment: {spell}"

    @cast.register(list)
    def _(spell: list):
        return f"Multi-cast: {', '.join(str(s) for s in spell)}"

    return cast


if __name__ == "__main__":
    spells = [10, 20, 30, 40]

    print("Testing spell reducer...")
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")

    print("\nTesting partial enchanter...")

    def base_enchant(target: str, power: int, element: str) -> str:
        return f"{element.capitalize()} \
            enchantment on {target} (power {power})"

    enchanters = partial_enchanter(base_enchant)
    print(enchanters['fire_enchant'](target='Sword'))
    print(enchanters['ice_enchant'](target='Shield'))

    print("\nTesting memoized fibonacci...")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    print("\nTesting spell dispatcher...")
    cast = spell_dispatcher()
    print(cast(42))
    print(cast("Thunder Strike"))
    print(cast(["fireball", "heal", "shield"]))
