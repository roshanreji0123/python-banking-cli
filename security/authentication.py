import os, json, hashlib

def hash_pin(pin: str, salt: bytes) -> str:
    return hashlib.pbkdf2_hmac(
        "sha256",
        pin.encode(),
        salt,
        100_000
    ).hex()
def verify_pin(stored_salt, stored_hash, entered_pin):
    return hash_pin(entered_pin, stored_salt) == stored_hash

