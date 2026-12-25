from datetime import date


def late_fines(loans, today):
    total = 0
    for title, due in loans:
        days_late = (today - due).days
        if days_late > 0:
            if days_late * 20 > 500:
                total = total + 500
            else:
                total = total + days_late * 20
    return total


if __name__ == "__main__":
    loans = [("The Harbor", date(2027, 3, 22)), ("Winter Bread", date(2027, 2, 1))]
    print(late_fines(loans, date(2027, 3, 29)), "cents")
