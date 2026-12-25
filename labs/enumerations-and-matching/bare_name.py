RED = "red"
GREEN = "green"


def advice(light: str) -> str:
    """Return what to do at a traffic light."""
    match light:
        case RED:
            return "stop"
        case GREEN:
            return "go"


print(advice("green"))
