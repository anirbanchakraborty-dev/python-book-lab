prices = {"tea": 2.5}

try:
    int("six")
except ValueError as error:
    print(type(error))
    print(error)

try:
    prices["cake"]
except KeyError as error:
    print(type(error))
    print(error)
