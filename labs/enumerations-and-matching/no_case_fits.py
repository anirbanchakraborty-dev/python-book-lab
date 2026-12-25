def advice(light: str) -> str | None:
    """Return what to do at a traffic light."""
    match light:
        case "red":
            return "stop"
        case "green":
            return "go"


for light in ["red", "green", "purple"]:
    print(light, advice(light))
