FILENAME: str = "ancient_fragment.txt"


def main() -> None:
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===")
    print(f"\nAccessing Storage Vault: {FILENAME}")

    try:
        f = open(FILENAME, "r")
    except FileNotFoundError:
        print("ERROR: Storage vault not found. Run data generator first.")
        return

    print("Connection established...")
    print("\nRECOVERED DATA:")

    data = f.read()
    print(data)

    f.close()
    print("\nData recovery complete. Storage unit disconnected.")


if __name__ == "__main__":
    main()
