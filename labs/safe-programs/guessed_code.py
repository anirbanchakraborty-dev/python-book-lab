"""Guesses a code made by random, and shows why secrets cannot be guessed so."""

import random
import secrets

LETTERS = "abcdefghijkmnpqrstuvwxyz23456789"


def weak_code(second):
    """Make a reset code from random, started with the time in seconds."""
    chooser = random.Random(second)
    return "".join(chooser.choice(LETTERS) for _ in range(10))


def safe_code():
    """Make a reset code from the computer's own source of chance."""
    return "".join(secrets.choice(LETTERS) for _ in range(10))


made_at = 45_296  # seconds after midnight, 12:34:56
code = weak_code(made_at)
print("the code sent by the program:", code)
print("the number of possible codes:", f"{len(LETTERS) ** 10:,}")

noon = 12 * 60 * 60
for tries, second in enumerate(range(noon, noon + 3600), start=1):
    if weak_code(second) == code:
        print(f"found after {tries:,} tries, made {second:,} seconds after midnight")
        break

wanted = safe_code()
found = any(weak_code(second) == wanted for second in range(24 * 60 * 60))
print("a code from secrets found by trying every second of the day:", found)
print("characters in token_hex(16):", len(secrets.token_hex(16)))
print("characters in token_urlsafe(32):", len(secrets.token_urlsafe(32)))
