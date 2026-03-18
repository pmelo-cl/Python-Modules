def main() -> None:
    """Create a new archive and inscribe critical data entries."""

    vault_file = "new_discovery.txt"

    entries = [
        "[ENTRY 001] New quantum algorithm discovered",
        "[ENTRY 002] Efficiency increased by 347%",
        "[ENTRY 003] Archived by Data Archivist trainee",
    ]

    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===")
    print()
    print(f"Initializing new storage unit: {vault_file}")

    file = None
    try:
        file = open(vault_file, 'w', encoding='utf-8')
        print("Storage unit created successfully...")
        print()
        print("Inscribing preservation data...")

        for entry in entries:
            file.write(entry + "\n")
            print(entry)

        print()
        print("Data inscription complete. Storage unit sealed.")
        print(
            f"Archive '{vault_file}' ready for long-term preservation."
        )
    finally:
        if file is not None:
            file.close()


if __name__ == "__main__":
    main()
