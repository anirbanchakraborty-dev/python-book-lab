"""Tries common passwords on a made-up list that stored plain hashes."""

import hashlib


def plain_hash(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


# Three invented people. The program knows only the hashes.
stored = {
    "anna": plain_hash("sunshine"),
    "omar": plain_hash("gravel-otter-lantern-42"),
    "maya": plain_hash("sunshine"),
}
for name, digest in stored.items():
    print(name, digest[:16] + "...")
print("anna and maya have the same hash:", stored["anna"] == stored["maya"])

COMMON = ["123456", "password", "qwerty", "sunshine", "football"]
table = {plain_hash(word): word for word in COMMON}
print("hashes worked out:", len(table))
for name, digest in stored.items():
    print(name, "->", table.get(digest, "not in the table"))
