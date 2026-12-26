"""A calculator that runs whatever is typed. Never build one this way."""

prices = {"tea": 30, "samosa": 15}

while True:
    typed = input("calculate: ")
    if typed == "stop":
        break
    try:
        print("=", eval(typed))
    except Exception as error:
        print("that did not work:", type(error).__name__)
print("the prices at the end:", prices)
