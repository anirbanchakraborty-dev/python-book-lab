from datetime import date, datetime

day = date.fromisoformat("2027-06-19")
print(day)
print(f"{day:%A}, {day.day} {day:%B %Y}")
print(day.isoformat())

typed = "19/06/2027 14:05"
moment = datetime.strptime(typed, "%d/%m/%Y %H:%M")
print(moment)
print(moment.strftime("%H:%M on %d %b"))
