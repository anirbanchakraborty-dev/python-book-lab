def average(readings: list[float]) -> float:
    """Return the average of some readings."""
    total = 0
    breakpoint()
    for reading in readings:
        total = reading
    return total / len(readings)


if __name__ == "__main__":
    print("Average:", average([12, 15, 11, 14]))
