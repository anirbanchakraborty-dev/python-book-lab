"""Exercise: works out a bill from a form that a browser sent. What is weak?"""


def bill(form):
    return int(form["price"]) * int(form["count"])


for form in [
    {"item": "samosa", "price": "15", "count": "4"},
    {"item": "samosa", "price": "1", "count": "4"},
    {"item": "samosa", "price": "15", "count": "-4"},
]:
    print(form, "-> to pay:", bill(form))
