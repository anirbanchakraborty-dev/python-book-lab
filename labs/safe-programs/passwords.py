"""Stores a password as a salt and a slow hash, and checks a typed one."""

import hashlib
import hmac
import secrets

COST = {"n": 2**14, "r": 8, "p": 5}


def slow_hash(password, salt):
    """Return 32 bytes that take much memory and work to make."""
    return hashlib.scrypt(password.encode("utf-8"), salt=salt, dklen=32, **COST)


def store(password):
    """Return the line to keep, which holds the salt and the hash."""
    salt = secrets.token_bytes(16)
    return f"{salt.hex()}:{slow_hash(password, salt).hex()}"


def matches(password, line):
    """Say whether the password is the one that the line was made from."""
    salt, digest = map(bytes.fromhex, line.split(":"))
    return hmac.compare_digest(slow_hash(password, salt), digest)


if __name__ == "__main__":
    print("memory for one hash, bytes:", f"{128 * COST['r'] * COST['n']:,}")
    anna, maya = store("sunshine"), store("sunshine")
    print("characters in one line:", len(anna))
    print("the same password, the same line:", anna == maya)
    print("anna types sunshine:", matches("sunshine", anna))
    print("maya types sunshine:", matches("sunshine", maya))
    print("anna types Sunshine:", matches("Sunshine", anna))
