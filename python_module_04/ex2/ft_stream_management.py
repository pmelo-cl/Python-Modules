import sys


def main() -> None:
    """Demonstrate proper use of stdin, stdout and stderr streams."""
    sys.stdout.write("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    sys.stdout.write("\n")

    archivist_id = input("Input Stream active. Enter archivist ID: ")
    status_report = input(
        "Input Stream active. Enter status report: "
    )

    sys.stdout.write("\n")
    sys.stdout.write(
        f"[STANDARD] Archive status from "
        f"{archivist_id}: {status_report}\n"
    )

    sys.stderr.write(
        "[ALERT] System diagnostic: Communication channels verified\n"
    )

    sys.stdout.write("[STANDARD] Data transmission complete\n")
    sys.stdout.write("\n")
    sys.stdout.write("Three-channel communication test successful.\n")


if __name__ == "__main__":
    main()
