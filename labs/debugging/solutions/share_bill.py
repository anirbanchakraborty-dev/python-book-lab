def with_tip(amount: float) -> float:
    """Return an amount with a tip of 10 percent."""
    return amount * 1.10


def share(amount: float, people: int) -> float:
    """Return what each person pays, the tip included."""
    return with_tip(amount) / people


def bill_lines(amount: float, people: int) -> list[str]:
    """Return the lines printed at the end of a meal."""
    total = with_tip(amount)
    each = share(amount, people)
    return [f"In all: {total:.2f}", f"Each of {people}: {each:.2f}"]


if __name__ == "__main__":
    print("\n".join(bill_lines(80, 4)))
