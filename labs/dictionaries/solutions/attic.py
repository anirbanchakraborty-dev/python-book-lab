WAYS = {
    "hall": {"north": "garden", "east": "kitchen", "up": "attic"},
    "kitchen": {"west": "hall", "south": "cellar"},
    "cellar": {"north": "kitchen"},
    "garden": {"south": "hall", "north": "road"},
    "attic": {"down": "hall"},
}


def next_room(room, direction):
    """Return the room that lies in a direction, or "" if there is no way."""
    return WAYS[room].get(direction, "")


assert next_room(next_room("hall", "up"), "down") == "hall"
assert next_room("attic", "north") == ""
for room, ways in WAYS.items():
    print(f"{room}: {', '.join(ways)}")
