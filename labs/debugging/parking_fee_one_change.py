# The first hour costs 3, and each further hour that has begun costs 2.
def fee(minutes: int) -> int:
    """Return the parking fee for a number of minutes."""
    if minutes <= 60:
        return 3
    return 3 + 2 * ((minutes - 60) // 60 + 1)


for minutes, right in [(30, 3), (60, 3), (61, 5), (90, 5), (120, 5), (121, 7)]:
    answer = fee(minutes)
    note = "" if answer == right else f", but {right} is right"
    print(f"{minutes:>4} minutes: {answer}{note}")
