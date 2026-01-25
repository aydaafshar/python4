from typing import List


def handle_archive(filename: str) -> None:
    try:
        is_routine = filename == "standard_archive.txt"

        if is_routine:
            print(f"ROUTINE ACCESS: Attempting access to '{filename}'...")
        else:
            print(f"CRISIS ALERT: Attempting access to '{filename}'...")
        with open(filename, "r", encoding="utf-8") as f:
            data = f.read()

        print(f"SUCCESS: Archive recovered - ``{data}''")
        print("STATUS: Normal operations resumed")
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable")
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained")
    except Exception:
        print("RESPONSE: Unknown system anomaly detected")
        print("STATUS: Crisis handled with caution")


def main() -> None:
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    FILES: List[str] = [
        "lost_archive.txt",
        "classified_vault.txt",
        "standard_archive.txt",
    ]
    for file in FILES:
        handle_archive(file)
        print()

    print("All crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()
