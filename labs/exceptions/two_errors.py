def share(total, people):
    """Print what each person pays, or say why it cannot be worked out."""
    try:
        each = float(total) / int(people)
    except ValueError:
        print(f"{total} and {people}: one of them is not a number")
    except ZeroDivisionError:
        print(f"{total} and {people}: nobody is there to pay")
    else:
        print(f"{total} and {people}: {each:.2f} each")


share("60", "4")
share("60", "four")
share("60", "0")
