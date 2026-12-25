from enum import Enum


class Status(Enum):
    """Where a parcel is."""

    PACKED = "packed"
    ON_THE_WAY = "on the way"
    DELIVERED = "delivered"


def message(status: Status) -> str:
    """Return what the customer is told."""
    match status:
        case Status.PACKED:
            return "Your parcel leaves today."
        case Status.ON_THE_WAY:
            return "Your parcel is on the road."
        case Status.DELIVERED:
            return "Your parcel is at the door."


for status in Status:
    print(status.value + ":", message(status))
