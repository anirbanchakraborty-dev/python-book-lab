from enum import Enum


class Light(Enum):
    """The states of a traffic light, with the seconds that each one lasts."""

    GREEN = 30
    YELLOW = 4
    RED = 26


def after(light: Light) -> Light:
    """Return the state that follows."""
    match light:
        case Light.GREEN:
            return Light.YELLOW
        case Light.YELLOW:
            return Light.RED
        case Light.RED:
            return Light.GREEN


light = Light.GREEN
clock = 0
for _ in range(4):
    print(f"{clock:>3} s  {light.name.lower()}")
    clock += light.value
    light = after(light)
