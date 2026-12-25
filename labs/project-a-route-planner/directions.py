"""Turns a route into lines that a driver can follow."""

from models import Road, Route


def join_roads(roads: list[Road]) -> list[Road]:
    """Make one road of neighbors that have the same name."""
    joined: list[Road] = []
    for road in roads:
        if joined and joined[-1].name == road.name:
            last = joined.pop()
            km, minutes = last.km + road.km, last.minutes + road.minutes
            road = Road(road.name, last.start, road.end, km, minutes)
        joined.append(road)
    return joined


def directions(route: Route) -> list[str]:
    """Return one line for each road, and a line with the totals."""
    lines = [f"Start in {route.towns[0]}."]
    for road in join_roads(route.roads):
        lines.append(f"Take {road.name} to {road.end}, {road.km:g} km.")
    lines.append(f"In all {route.km:g} km, {route.minutes:g} minutes.")
    return lines
