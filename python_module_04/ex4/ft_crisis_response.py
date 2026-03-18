def handle_crisis(filename: str) -> str:
    """
    Attempt to access an archive file and handle all crisis types.

    Returns the file content on success, None on any failure.
    """
    is_routine = not filename.startswith("lost_") and \
        not filename.startswith("classified_")

    if is_routine:
        print(f"ROUTINE ACCESS: Attempting access to '{filename}'...")
    else:
        print(f"CRISIS ALERT: Attempting access to '{filename}'...")

    try:
        with open(filename, 'r', encoding='utf-8') as vault:
            content = vault.read().strip()
            print(f"SUCCESS: Archive recovered - '{content}'")
            print("STATUS: Normal operations resumed")
            return content
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable")
        return None
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained")
        return None
    except Exception as e:
        print(f"RESPONSE: Unexpected anomaly detected - {e}")
        print("STATUS: Crisis handled, system recovered")
        return None


def main() -> None:
    """Run the crisis response system across multiple archive scenarios."""
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===")
    print()

    scenarios = [
        "lost_archive.txt",
        "classified_vault.txt",
        "standard_archive.txt",
    ]

    for filename in scenarios:
        handle_crisis(filename)
        print()

    print(
        "All crisis scenarios handled successfully. Archives secure."
    )


if __name__ == "__main__":
    main()
