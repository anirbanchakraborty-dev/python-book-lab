PLANETS = (
    "Mercury", "Venus", "Earth", "Mars",
    "Jupiter", "Saturn", "Uranus", "Neptune",
)  # fmt: skip


def between(first, second):
    """Return the planets that lie between two others, going outward."""
    names = []
    inside = False
    for planet in PLANETS:
        if planet == second:
            inside = False
        if inside:
            names.append(planet)
        if planet == first:
            inside = True
    return names


assert between("Venus", "Earth") == []
print("Fourth from the Sun:", PLANETS[3])
print("From Earth to Saturn:", between("Earth", "Saturn"))
