from datetime import date

opening = date(2027, 6, 19)
print(opening)
print(opening.year, opening.month, opening.day)
print(opening.weekday())
print(opening < date(2027, 7, 1))
print(opening.replace(year=2028))
