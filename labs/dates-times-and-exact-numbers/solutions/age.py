from datetime import date


def age(born, today):
    """Return a person's age in whole years on the given day."""
    years = today.year - born.year
    if (today.month, today.day) < (born.month, born.day):
        years -= 1
    return years


born = date(1994, 8, 23)
print(age(born, date(2027, 8, 22)))
print(age(born, date(2027, 8, 23)))
print(age(date(2004, 2, 29), date(2027, 2, 28)))
print(age(date(2004, 2, 29), date(2027, 3, 1)))
