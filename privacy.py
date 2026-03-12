import hashlib

SALT = "INSIDER_THREAT_SALT_2025"  # keep constant, do NOT change later

def hash_user(username: str) -> str:
    data = (username + SALT).encode("utf-8")
    return hashlib.sha256(data).hexdigest()[:10]  # short hash for readability
