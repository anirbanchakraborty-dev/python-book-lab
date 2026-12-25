def describe(room):
    """Return the words that describe a room."""
    if room == "hall":
        return "You are in the hall. Ways lead north and east."
    elif room == "kitchen":
        return "You are in the kitchen. Ways lead west and south."
    elif room == "cellar":
        return "You are in the cellar. A way leads north."
    elif room == "garden":
        return "You are in the garden. A way leads south, and a gate north."
    elif room == "road":
        return "You are on the road, and free."


print(describe("hall"))
print(describe("cellar"))
print(describe("attic"))
