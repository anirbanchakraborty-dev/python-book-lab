"""Runs the bytecode of a small function, and shows the stack at each step.

It knows only the instructions that the functions of this chapter use, under
the names they have in Python 3.15.
"""

import dis
import operator

WORK = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "bool(>)": operator.gt,
    "bool(<)": operator.lt,
}


def run(function, *args):
    """Do what the interpreter does, one instruction at a time."""
    steps = list(dis.get_instructions(function))
    place_of = {step.offset: place for place, step in enumerate(steps)}
    names = dict(zip(function.__code__.co_varnames, args))
    stack = []
    place = 0
    print(f"{'instruction':34} {'works on':16} {'stack':12} names")
    while True:
        step = steps[place]
        place += 1
        name = step.opname
        if name == "LOAD_FAST_BORROW_LOAD_FAST_BORROW":
            stack.extend(names[one] for one in step.argval)
        elif name == "LOAD_FAST_BORROW":
            stack.append(names[step.argval])
        elif name == "LOAD_SMALL_INT":
            stack.append(step.argval)
        elif name == "STORE_FAST":
            names[step.argval] = stack.pop()
        elif name in ("BINARY_OP", "COMPARE_OP"):
            second = stack.pop()
            first = stack.pop()
            stack.append(WORK[step.argrepr](first, second))
        elif name == "POP_JUMP_IF_FALSE":
            if not stack.pop():
                place = place_of[step.argval]
        elif name == "JUMP_BACKWARD":
            place = place_of[step.argval]
        elif name not in ("RESUME", "NOT_TAKEN", "RETURN_VALUE"):
            raise ValueError(f"this machine does not know {name}")
        about = step.argrepr or ("" if step.argval is None else step.argval)
        kept = ", ".join(f"{key}={value}" for key, value in names.items())
        print(f"{name:34} {str(about):16} {str(stack):12} {kept}")
        if name == "RETURN_VALUE":
            return stack.pop()
