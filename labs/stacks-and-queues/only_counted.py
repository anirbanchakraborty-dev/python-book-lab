"""Counts brackets without a stack, and is wrong about two of the formulas."""


def counts_agree(formula):
    """Return whether every kind opens as often as it closes."""
    return (
        formula.count("(") == formula.count(")")
        and formula.count("[") == formula.count("]")
    )


for formula in ["(1 + [2])", "((1 + 2)", ")1 + 2(", "(1 + [2) * 3]"]:
    print(f"{formula:15} {counts_agree(formula)}")
