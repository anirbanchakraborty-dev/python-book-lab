"""Compares two functions whose answers are the same."""

import dis


def in_numbers():
    return 60 * 60 * 24


def with_names(minutes, hours):
    return 60 * minutes * hours


print(in_numbers(), with_names(60, 24))
for function in [in_numbers, with_names]:
    print(function.__name__)
    for step in dis.get_instructions(function):
        about = "" if step.argval is None else step.argrepr or step.argval
        print(f"   {step.opname:18} {about}".rstrip())
