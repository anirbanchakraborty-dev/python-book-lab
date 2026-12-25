"""Plans the money for a class trip, one named part at a time."""

from tables import show

rows = []


def groups_needed(things, size):
    groups = things // size
    if things % size > 0:
        groups = groups + 1
    rows.append(["Groups needed", f"{things} things, {size} in a group", f"{groups} groups"])
    return groups


def bus_cost(people, seats, price):
    cost = groups_needed(people, seats) * price
    rows.append(["Bus cost", f"{people} people, {seats} seats, {price} a bus", cost])
    return cost


def ticket_cost(people, price):
    cost = people * price
    rows.append(["Ticket cost", f"{people} people, {price} a ticket", cost])
    return cost


def price_for_each(total, students):
    assert total % students == 0
    price = total // students
    rows.append(["Price for each student", f"{total} in all, {students} students", price])
    return price


def trip(students, adults, seats, bus_price, ticket_price):
    people = students + adults
    total = bus_cost(people, seats, bus_price) + ticket_cost(people, ticket_price)
    return price_for_each(total, students)


if __name__ == "__main__":
    trip(students=26, adults=4, seats=25, bus_price=120, ticket_price=5)
    show(["Part", "What goes in", "What comes out"], rows)
