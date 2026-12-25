"""What a route planner refuses, as exception classes."""


class RouteError(Exception):
    """Anything that the route planner refuses."""


class MapDamaged(RouteError):
    """A file does not hold a table of roads."""


class UnknownTown(RouteError):
    """A town is not on the map."""


class SamePlace(RouteError):
    """The journey starts where it ends."""


class NoWay(RouteError):
    """No roads lead from the one town to the other."""
