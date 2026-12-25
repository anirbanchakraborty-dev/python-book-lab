def is_leap(year):
    """Return whether a year has 29 February."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def month_length(month, year):
    """Return the number of days in a month, where 1 is January."""
    if month == 2:
        return 29 if is_leap(year) else 28
    if month == 4 or month == 6 or month == 9 or month == 11:
        return 30
    return 31


print(is_leap(2028), is_leap(2027), is_leap(1900), is_leap(2000))
print(month_length(2, 2028))
print(month_length(2, 2027))

total = 0
for month in range(1, 13):
    total += month_length(month, 2027)
print("Days in 2027:", total)
