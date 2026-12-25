"""Makes a report about orders. One of its functions takes most of the time."""


def read_orders():
    return [f"customer{number * 7 % 3000},{number % 90}" for number in range(6000)]


def customers(lines):
    """Return each customer once, in the order of the first order."""
    names = []
    for line in lines:
        name = line.split(",")[0]
        if name not in names:
            names.append(name)
    return names


def total(lines):
    return sum(int(line.split(",")[1]) for line in lines)


def report():
    lines = read_orders()
    print(len(customers(lines)), "customers,", total(lines), "euros")


report()
