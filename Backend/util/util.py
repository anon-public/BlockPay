import hashlib

def Hash256(s):
    # Double hashing

    return hashlib.sha256(hashlib.sha256(s).digest()).digest()