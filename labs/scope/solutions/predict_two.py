number = 5


def add_one(number):
    number += 1
    return number


def show():
    print(number)


add_one(number)
show()
number = add_one(number)
show()
