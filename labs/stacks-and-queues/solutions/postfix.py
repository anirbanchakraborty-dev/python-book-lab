"""Works out a sum in which every sign stands behind its two numbers."""


def work_out(formula, shown=False):
    """Return the value of a postfix formula such as 3 4 + 2 *."""
    stack = []
    for word in formula.split():
        if word in ("+", "-", "*"):
            if len(stack) < 2:
                raise ValueError(f"{word} needs two numbers")
            second = stack.pop()  # the newest number is the right-hand one
            first = stack.pop()
            if word == "+":
                stack.append(first + second)
            elif word == "-":
                stack.append(first - second)
            else:
                stack.append(first * second)
        else:
            stack.append(int(word))
        if shown:
            print(f"  {word:2} {stack}")
    if len(stack) != 1:
        raise ValueError(f"{len(stack)} numbers are left")
    return stack[0]


print("(3 + 4) * (10 - 8)")
print(work_out("3 4 + 10 8 - *", shown=True))
for formula in ["7", "8 10 -", "3 +", "3 4", "", "3 x +"]:
    try:
        print(f"{formula!r}: {work_out(formula)}")
    except ValueError as error:
        print(f"{formula!r}: {error}")
