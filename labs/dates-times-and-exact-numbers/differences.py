from datetime import date, timedelta

borrowed = date(2028, 2, 20)
due = borrowed + timedelta(days=14)
print("Due on", due)

late = date(2028, 3, 9) - due
print(late)
print(type(late))
print(late.days, "days late")

week = timedelta(weeks=1)
print([str(due + week * number) for number in range(3)])
