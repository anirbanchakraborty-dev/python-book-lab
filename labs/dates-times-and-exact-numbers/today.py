from datetime import date

today = date.today()
print(f"{today} is day {today:%j} of the year.")
