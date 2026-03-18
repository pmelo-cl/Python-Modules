import sys


def main():
    """Analyze player scores provided as command line arguments."""
    print("=== Player Score Analytics ===")

    if len(sys.argv) == 1:
        print(
            "No scores provided. "
            "Usage: python3 ft_score_analytics.py <score1> <score2> ..."
        )
        return

    scores = []
    invalid = []

    for arg in sys.argv[1:]:
        try:
            scores.append(int(arg))
        except ValueError:
            invalid.append(arg)

    if invalid:
        print(f"Invalid scores ignored: {invalid}")

    if not scores:
        print("No valid scores to process.")
        return

    total = sum(scores)
    average = total / len(scores)
    high = max(scores)
    low = min(scores)
    score_range = high - low

    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    print(f"Total score: {total}")
    print(f"Average score: {average}")
    print(f"High score: {high}")
    print(f"Low score: {low}")
    print(f"Score range: {score_range}")


if __name__ == "__main__":
    main()
