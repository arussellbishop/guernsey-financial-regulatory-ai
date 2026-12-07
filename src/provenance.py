"""Byte-level integrity checks; hashes do not establish authenticity."""
import hashlib
import hmac

def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()

def integrity_matches(data, expected):
    return hmac.compare_digest(sha256_bytes(data), expected.lower())
