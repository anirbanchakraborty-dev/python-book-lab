type Stop = tuple[str, int]
type Route = list[Stop]


def last_stop(route: Route) -> str:
    """Return the name of the stop that is reached last."""
    return max(route, key=lambda stop: stop[1])[0]


bus: Route = [("Market", 0), ("Harbor", 7), ("Hospital", 12)]
print(last_stop(bus))
print(Route)
print(type(bus))
