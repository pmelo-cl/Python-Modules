def main() -> None:
    """Demonstrate secure vault operations using context managers."""

    classified_read = "classified_data.txt"
    security_write = "security_protocols.txt"

    classified_content = (
        "[CLASSIFIED] New security protocols archived"
    )

    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===")
    print()
    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols")
    print()

    print("SECURE EXTRACTION:")
    with open(classified_read, 'r', encoding='utf-8') as vault:
        content = vault.read()
        for line in content.strip().splitlines():
            print(line)

    print()
    print("SECURE PRESERVATION:")
    with open(security_write, 'w', encoding='utf-8') as vault:
        vault.write(classified_content + "\n")
        print(classified_content)

    print("Vault automatically sealed upon completion")
    print()
    print(
        "All vault operations completed with maximum security."
    )


if __name__ == "__main__":
    main()
