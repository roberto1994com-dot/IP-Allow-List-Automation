"""
IP Allow List Automation
Author: Roberto Almaguer

This script updates an authorized IP allow list by removing
IP addresses contained in a revoked list.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

ALLOW_LIST_FILE = INPUT_DIR / "allow_list.txt"
REMOVE_LIST_FILE = INPUT_DIR / "remove_list.txt"
OUTPUT_FILE = OUTPUT_DIR / "updated_allow_list.txt"


def main():
    try:
        # Read files
        with open(ALLOW_LIST_FILE, "r") as file:
            authorized_ips = file.read().split()

        with open(REMOVE_LIST_FILE, "r") as file:
            revoked_ips = file.read().split()

        total_authorized = len(authorized_ips)
        total_revoked = len(revoked_ips)

        # Remove revoked IPs
        updated_ips = [
            ip for ip in authorized_ips
            if ip not in revoked_ips
        ]

        removed_ips = total_authorized - len(updated_ips)

        # Save updated allow list
        OUTPUT_DIR.mkdir(exist_ok=True)

        with open(OUTPUT_FILE, "w") as file:
            file.write("\n".join(updated_ips))

        # Console output
        print("=" * 45)
        print(" IP Allow List Automation")
        print("=" * 45)
        print(f"Authorized IPs : {total_authorized}")
        print(f"Revoked IPs    : {total_revoked}")
        print(f"Removed IPs    : {removed_ips}")
        print(f"Remaining IPs  : {len(updated_ips)}")
        print()
        print(f"Output file created successfully:")
        print(f"{OUTPUT_FILE}")
        print("=" * 45)

    except FileNotFoundError as error:
        print(f"Error: {error}")
    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()