from datetime import date, timedelta


def first_monday(year, month):
    """Return the date of the first Monday of a month."""
    day = date(year, month, 1)
    while day.weekday() != 0:
        day += timedelta(days=1)
    return day


for month in [1, 2, 3]:
    print(first_monday(2027, month))
