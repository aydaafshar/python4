def handle_archive(filename):
    try:
        with open(filename, "r") as f:
            data = f.read()
        print(f"ROUTINE ACCESS: Attempting access to '{filename}'...")
        print(f"SUCCESS: Archive recovered - ``{data}''")
        print("STATUS: Normal operations resumed")
    except FileNotFoundError:
        print(f"CRISIS ALERT: Attempting access to '{filename}'...")
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable")
    except PermissionError:
        print(f"CRISIS ALERT: Attempting access to '{filename}'...")
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained")
    except Exception:
        print(f"CRISIS ALERT: Attempting access to '{filename}'...")
        print("RESPONSE: Unknown system anomaly detected")
        print("STATUS: Crisis handled with caution")


def main():
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    FILES = [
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
