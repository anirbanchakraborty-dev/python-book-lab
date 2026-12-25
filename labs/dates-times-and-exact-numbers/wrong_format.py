from datetime import date, datetime

for text in ["2027-06-19", "2027-13-19", "19 June"]:
    try:
        print("Read:", date.fromisoformat(text))
    except ValueError:
        print("Not a date:", text)

try:
    datetime.strptime("06/19/2027", "%d/%m/%Y")
except ValueError as error:
    print(error)
