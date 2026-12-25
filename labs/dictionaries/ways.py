WAYS = {
    "hall": {"north": "garden", "east": "kitchen"},
    "kitchen": {"west": "hall", "south": "cellar"},
    "cellar": {"north": "kitchen"},
    "garden": {"south": "hall", "north": "road"},
}


def next_room(room, direction):
    """Return the room that lies in a direction, or "" if there is no way."""
    return WAYS[room].get(direction, "")


# These are the checks from the text adventure, unchanged.
assert next_room(next_room("hall", "north"), "south") == "hall"
assert next_room(next_room("hall", "east"), "west") == "hall"
assert next_room(next_room("kitchen", "south"), "north") == "kitchen"
assert next_room("garden", "north") == "road"
assert next_room("hall", "west") == ""
assert next_room("cellar", "south") == ""
print("Every check passed.")
