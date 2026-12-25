def describe(place: tuple[int, int]) -> str:
    """Say where a place lies, seen from the market at (0, 0)."""
    match place:
        case (0, 0):
            return "at the market"
        case (0, north):
            return f"{north} streets north"
        case (east, 0):
            return f"{east} streets east"
        case (east, north) if east == north:
            return f"{east} streets along the diagonal road"
        case (east, north):
            return f"{east} streets east and {north} north"


for place in [(0, 0), (0, 3), (5, 0), (4, 4), (2, 7)]:
    print(place, describe(place))
