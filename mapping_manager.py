import csv
import os
from privacy import hash_user

MAPPING_FILE = "user_mapping.csv"

def store_mapping(username):
    hashed = hash_user(username)

    if not os.path.exists(MAPPING_FILE):
        with open(MAPPING_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["hash", "user"])

    with open(MAPPING_FILE, "r") as f:
        existing = f.read()
        if hashed in existing:
            return hashed

    with open(MAPPING_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([hashed, username])

    return hashed

def view_mapping():
    PASSWORD = "admin123"  # demo password (mention hashing in report)

    entered = input("Enter admin password: ")
    if entered != PASSWORD:
        print("❌ Access denied")
        return

    with open(MAPPING_FILE, "r") as f:
        print("\n--- USER HASH MAPPING ---")
        print(f.read())
