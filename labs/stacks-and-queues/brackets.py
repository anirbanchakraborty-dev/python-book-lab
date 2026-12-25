"""Checks that every bracket in a formula is closed by its partner."""

PARTNER = {")": "(", "]": "[", "}": "{"}


def check(formula, shown=False):
    """Return what is wrong with the brackets, or "matched"."""
    opened = []
    for place, sign in enumerate(formula, start=1):
        if sign in PARTNER.values():
            opened.append(sign)
        elif sign in PARTNER:
            if not opened:
                return f"{sign} at {place} closes nothing"
            last = opened.pop()
            if last != PARTNER[sign]:
                return f"{sign} at {place} cannot close {last}"
        else:
            continue
        if shown:
            print(f"  {place:>2} {sign}  {' '.join(opened) or 'empty'}")
    if opened:
        return f"{opened[-1]} is never closed"
    return "matched"


formula = "2 * (3 + [4 - 1])"
print(formula)
print(check(formula, shown=True))
print()
for formula in ["(1 + 2) * 3", "(1 + [2) * 3]", "1 + 2)", "((1 + 2)", "", "7"]:
    print(f"{formula:15} {check(formula)}")
