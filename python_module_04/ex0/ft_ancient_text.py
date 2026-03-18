def main() -> None:
    """Recover ancient data from the storage vault."""

    vault_file = "ancient_fragment.txt"

    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===")
    print()
    print(f"Accessing Storage Vault: {vault_file}")

    file = None
    try:
        file = open(vault_file, 'r', encoding='utf-8')
        print("Connection established...")
        print()
        print("RECOVERED DATA:")
        content = file.read()
        print(content)
        print("Data recovery complete. Storage unit disconnected.")
    except FileNotFoundError:
        print(
            "ERROR: Storage vault not found. "
            "Run data generator first."
        )
    finally:
        if file is not None:
            file.close()


if __name__ == "__main__":
    main()
