import functools
import time
from typing import Callable


def spell_timer(func: Callable) -> Callable:
    """Decorator that measures and prints function execution time."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> Callable:
    """Decorator factory that validates the first
     positional argument as power."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(self_or_power, *args, **kwargs):
            power = args[1] if hasattr(self_or_power, '__class__') and \
                not isinstance(self_or_power, int) else self_or_power
            if isinstance(self_or_power, int):
                power = self_or_power
            else:
                power = args[1] if args else kwargs.get('power', 0)
            if power < min_power:
                return "Insufficient power for this spell"
            return func(self_or_power, *args, **kwargs)
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable:
    """Decorator factory that retries a function up to max_attempts times."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print(
                        f"Spell failed, retrying... "
                        f"(attempt {attempt}/{max_attempts})"
                    )
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator


class MageGuild:
    """Guild of mages with validation and spell-casting capabilities."""

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        """Check if the mage name is at least 3
         chars and only letters/spaces."""
        return len(name) >= 3 and all(c.isalpha() or c.isspace() for c in name)

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        """Cast a spell with the given name and power level."""
        return f"Successfully cast {spell_name} with {power} power"


if __name__ == "__main__":
    print("Testing spell timer...")

    @spell_timer
    def fireball() -> str:
        time.sleep(0.1)
        return "Fireball cast!"

    result = fireball()
    print(f"Result: {result}")

    print("\nTesting retry spell...")
    attempts = {'count': 0}

    @retry_spell(max_attempts=3)
    def unstable_spell() -> str:
        attempts['count'] += 1
        if attempts['count'] < 3:
            raise ValueError("Spell unstable!")
        return "Spell stabilized!"

    print(unstable_spell())

    print("\nTesting MageGuild...")
    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("X2"))

    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Spark", 5))
