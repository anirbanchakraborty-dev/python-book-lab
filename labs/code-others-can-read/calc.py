from datetime import date


def calc(d, t):
    x = 0
    for i in d:
        n = (t - i[1]).days
        if n > 0:
            if n * 20 > 500:
                x = x + 500
            else:
                x = x + n * 20
    return x


if __name__ == "__main__":
    a = [("The Harbor", date(2027, 3, 22)), ("Winter Bread", date(2027, 2, 1))]
    print(calc(a, date(2027, 3, 29)))
