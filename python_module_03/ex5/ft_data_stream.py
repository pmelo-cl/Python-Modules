import time


def game_event_generator(count):
    """Generate game events one at a time using yield."""
    players = ["alice", "bob", "charlie", "diana", "eve"]
    event_types = [
        "killed monster", "found treasure",
        "leveled up", "died", "logged in"
    ]
    levels = [1, 3, 5, 8, 10, 12, 15, 20, 25, 30]

    for i in range(1, count + 1):
        player = players[i % len(players)]
        event = event_types[i % len(event_types)]
        level = levels[i % len(levels)]
        yield {"id": i, "player": player, "event": event, "level": level}


def fibonacci_generator():
    """Generate Fibonacci numbers indefinitely."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def prime_generator():
    """Generate prime numbers indefinitely."""
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    n = 2
    while True:
        if is_prime(n):
            yield n
        n += 1


def process_stream(event_count):
    """Process a stream of game events and collect analytics."""
    print(f"Processing {event_count} game events...\n")

    total_events = 0
    high_level_count = 0
    treasure_count = 0
    levelup_count = 0

    start = time.time()

    for event in game_event_generator(event_count):
        total_events += 1

        if total_events <= 3:
            print(
                f"Event {event['id']}: "
                f"Player {event['player']} (level {event['level']}) "
                f"{event['event']}"
            )
        elif total_events == 4:
            print("...")

        if event["level"] >= 10:
            high_level_count += 1
        if "treasure" in event["event"]:
            treasure_count += 1
        if "leveled up" in event["event"]:
            levelup_count += 1

    elapsed = round(time.time() - start, 3)

    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {total_events}")
    print(f"High-level players (10+): {high_level_count}")
    print(f"Treasure events: {treasure_count}")
    print(f"Level-up events: {levelup_count}")
    print("Memory usage: Constant (streaming)")
    print(f"Processing time: {elapsed} seconds")


def main():
    """Run the Game Data Stream Processor demonstration."""
    print("=== Game Data Stream Processor ===")

    process_stream(1000)

    print("\n=== Generator Demonstration ===")

    fib_gen = fibonacci_generator()
    fib_values = []
    for _ in range(10):
        fib_values.append(next(fib_gen))
    print(f"Fibonacci sequence (first 10): {', '.join(map(str, fib_values))}")

    prime_gen = prime_generator()
    prime_values = []
    for _ in range(5):
        prime_values.append(next(prime_gen))
    print(f"Prime numbers (first 5): {', '.join(map(str, prime_values))}")


if __name__ == "__main__":
    main()
