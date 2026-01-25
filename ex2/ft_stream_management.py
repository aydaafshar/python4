import sys


def main() -> None:
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===")

    archivist_id = input("\nInput Stream active. Enter archivist ID: ")
    status = input("Input Stream active. Enter status report: ")

    sys.stdout.write(f"\n[STANDARD] Archive status from"
                     f" {archivist_id}: {status}\n")

    if not archivist_id or not status:
        sys.stderr.write("[ALERT] Invalid input detected:"
                         "missing archivist data\n")
    else:
        sys.stderr.write("[ALERT] System diagnostic:"
                         " Communication channels verified\n")
    sys.stdout.write("[STANDARD] Data transmission complete\n")
    sys.stdout.write("\nThree-channel communication test successful.\n")


if __name__ == "__main__":
    main()
