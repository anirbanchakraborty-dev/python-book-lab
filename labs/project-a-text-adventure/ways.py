def next_room(room, direction):
    """Return the room that lies in a direction, or "" if there is no way."""
    if room == "hall":
        if direction == "north":
            return "garden"
        elif direction == "east":
            return "kitchen"
    elif room == "kitchen":
        if direction == "west":
            return "hall"
        elif direction == "south":
            return "cellar"
    elif room == "cellar":
        if direction == "north":
            return "kitchen"
    elif room == "garden":
        if direction == "south":
            return "hall"
        elif direction == "north":
            return "road"
    return ""


# Every way can be walked back, except the last one.
assert next_room(next_room("hall", "north"), "south") == "hall"
assert next_room(next_room("hall", "east"), "west") == "hall"
assert next_room(next_room("kitchen", "south"), "north") == "kitchen"
assert next_room("garden", "north") == "road"
assert next_room("hall", "west") == ""
assert next_room("cellar", "south") == ""
print("Every check passed.")
