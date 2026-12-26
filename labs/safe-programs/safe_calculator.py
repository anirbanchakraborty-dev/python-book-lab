"""A calculator that knows four signs and numbers, and runs nothing else."""

import ast

LONGEST = 80  # characters


def calculate(text):
    """Work out a sum, or raise ValueError when it is anything else."""
    if len(text) > LONGEST:
        raise ValueError(f"longer than {LONGEST} characters")
    try:
        tree = ast.parse(text.strip(), mode="eval")
    except SyntaxError:
        raise ValueError("not written as a sum") from None
    try:
        return value_of(tree.body)
    except ZeroDivisionError:
        raise ValueError("a division by zero") from None


def value_of(node):
    """Return the value of one part of the tree."""
    match node:
        case ast.Constant(value=number) if type(number) in (int, float):
            return number
        case ast.UnaryOp(op=ast.USub(), operand=part):
            return -value_of(part)
        case ast.BinOp(left=left, op=ast.Add(), right=right):
            return value_of(left) + value_of(right)
        case ast.BinOp(left=left, op=ast.Sub(), right=right):
            return value_of(left) - value_of(right)
        case ast.BinOp(left=left, op=ast.Mult(), right=right):
            return value_of(left) * value_of(right)
        case ast.BinOp(left=left, op=ast.Div(), right=right):
            return value_of(left) / value_of(right)
        case _:
            part = getattr(node, "op", node)  # the sign, when there is one
            raise ValueError(f"{type(part).__name__} is not allowed")


if __name__ == "__main__":
    while True:
        typed = input("calculate: ")
        if typed == "stop":
            break
        try:
            print("=", calculate(typed))
        except ValueError as error:
            print("refused:", error)
