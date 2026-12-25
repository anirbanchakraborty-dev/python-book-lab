from enum import Enum


class Light(Enum):
    """The colors of a traffic light."""

    RED = "red"
    GREEN = "green"


def advice(light: Light) -> str:
    """Return what to do at a traffic light."""
    match light:
        case Light.RED:
            return "stop"
        case Light.GREEN:
            return "go"


print(advice(Light.GREEN))
