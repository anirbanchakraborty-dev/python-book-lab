from typing import Literal, TypedDict

type Sky = Literal["sun", "cloud", "rain"]


class Weather(TypedDict):
    """The weather of one day."""

    day: str
    degrees: float
    sky: Sky


def days_with(records: list[Weather], sky: Sky) -> list[str]:
    """Return the days that had one kind of sky."""
    return [record["day"] for record in records if record["sky"] == sky]


week: list[Weather] = [
    {"day": "Monday", "degrees": 14.5, "sky": "rain"},
    {"day": "Tuesday", "degrees": 17, "sky": "sun"},
    {"day": "Wednesday", "degrees": 15, "sky": "rain"},
]
print(days_with(week, "rain"))
print(days_with(week, "cloud"))
