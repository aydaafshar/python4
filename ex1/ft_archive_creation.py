FILENAME: str = "new_discovery.txt"


def main() -> None:
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===")
    print()
    print(f"Initializing new storage unit: {FILENAME}")

    f = open(FILENAME, "w")
    print("Storage unit created successfully...")
    print()
    print("Inscribing preservation data...")

    print("[ENTRY 001] New quantum algorithm discovered")
    f.write("[ENTRY 001] New quantum algorithm discovered\n")

    print("[ENTRY 002] Efficiency increased by 347%")
    f.write("[ENTRY 002] Efficiency increased by 347%\n")

    print("[ENTRY 003] Archived by Data Archivist trainee\n")
    f.write("[ENTRY 003] Archived by Data Archivist trainee\n")

    f.close()

    print("Data inscription complete. Storage unit sealed.")
    print(f"Archive '{FILENAME}' ready for long-term preservation.")


if __name__ == "__main__":
    main()
