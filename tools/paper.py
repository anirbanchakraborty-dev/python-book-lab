"""Run a program for the paper computer and print one table row for each step.

The paper computer has twenty numbered memory boxes, one working box and a
marker that shows which box is carried out next. A program is a text file with
one box on each line: the number of the box, what it holds, and an optional
note in brackets.

    1   load 5
    2   add 6
    3   print
    4   stop
    5   7        (the first number)
    6   8        (the second number)

Use it with: python tools/paper.py program.paper
"""

import re
import sys
from dataclasses import dataclass
from pathlib import Path

BOXES = 20
MOST_STEPS = 1000

LINE = re.compile(
    r"(?P<box>\d+)\s+"
    r"(?:(?P<number>-?\d+)"
    r"|(?P<name>load|store|add|subtract|jump if zero to)\s+(?P<target>\d+)"
    r"|(?P<alone>print|stop))"
    r"\s*(?:\([^()]*\))?"
)


@dataclass(frozen=True)
class Instruction:
    name: str
    target: int | None = None

    def __str__(self) -> str:
        return self.name if self.target is None else f"{self.name} {self.target}"


@dataclass(frozen=True)
class Step:
    marker: int
    instruction: str
    working: int | None
    changed: tuple[int, int] | None = None
    printed: int | None = None
    note: str = ""


class PaperError(Exception):
    """A program the paper computer cannot carry out, and the steps before it."""

    def __init__(self, message: str, steps: list[Step] | None = None):
        super().__init__(message)
        self.steps = steps or []


def check_box(box: int) -> int:
    if not 1 <= box <= BOXES:
        raise PaperError(f"there is no box {box}")
    return box


def read(text: str) -> dict[int, Instruction | int]:
    """Turn the text of a program into the contents of the memory boxes."""
    memory: dict[int, Instruction | int] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        found = LINE.fullmatch(line)
        if not found:
            raise PaperError(f"the line '{line}' cannot be read")
        box = check_box(int(found["box"]))
        if box in memory:
            raise PaperError(f"box {box} is filled twice")
        if found["number"]:
            memory[box] = int(found["number"])
        elif found["alone"]:
            memory[box] = Instruction(found["alone"])
        else:
            memory[box] = Instruction(found["name"], check_box(int(found["target"])))
    return memory


def number_in(memory: dict[int, Instruction | int], box: int) -> int:
    if box not in memory:
        raise PaperError(f"box {box} is empty")
    if isinstance(memory[box], Instruction):
        raise PaperError(f"box {box} holds an instruction, not a number")
    return memory[box]


def instruction_in(memory: dict[int, Instruction | int], box: int) -> Instruction:
    check_box(box)
    if box not in memory:
        raise PaperError(f"box {box} is empty")
    if not isinstance(memory[box], Instruction):
        raise PaperError(f"box {box} holds the number {memory[box]}, not an instruction")
    return memory[box]


def run_paper(text: str) -> list[Step]:
    """Carry out a program and return its steps, or raise PaperError."""
    memory = read(text)
    steps: list[Step] = []
    marker = 1
    working: int | None = None
    try:
        while True:
            instruction = instruction_in(memory, marker)
            if len(steps) == MOST_STEPS:
                raise PaperError(f"the program did not stop after {MOST_STEPS:,} steps")
            name, target = instruction.name, instruction.target
            changed = printed = None
            note = ""
            following = marker + 1
            if name not in ("load", "stop") and working is None:
                raise PaperError("the working box is empty")
            if name == "load":
                working = number_in(memory, target)
            elif name == "add":
                working += number_in(memory, target)
            elif name == "subtract":
                working -= number_in(memory, target)
            elif name == "store":
                memory[target] = working
                changed = (target, working)
                note = f"box {target} becomes {working}"
            elif name == "print":
                printed = working
                note = f"{working} is printed"
            elif name == "jump if zero to":
                if working == 0:
                    following = target
                    note = f"the marker moves to {target}"
                else:
                    note = "no jump"
            else:
                note = "the program ends"
            steps.append(Step(marker, str(instruction), working, changed, printed, note))
            if name == "stop":
                return steps
            marker = following
    except PaperError as mistake:
        raise PaperError(str(mistake), steps) from None


def table(steps: list[Step]) -> str:
    """Lay the steps out as a table, one row for each."""
    rows = [["Step", "Marker", "Instruction", "Working box", "What happens"]]
    for count, step in enumerate(steps, start=1):
        working = "" if step.working is None else str(step.working)
        rows.append([str(count), str(step.marker), step.instruction, working, step.note])
    widths = [max(len(row[column]) for row in rows) for column in range(len(rows[0]))]
    rows.insert(1, ["-" * width for width in widths])
    return "\n".join(
        "| " + " | ".join(cell.ljust(width) for cell, width in zip(row, widths)) + " |"
        for row in rows
    )


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("Use it with: python tools/paper.py program.paper", file=sys.stderr)
        return 2
    try:
        steps = run_paper(Path(argv[0]).read_text(encoding="utf-8"))
    except PaperError as mistake:
        if mistake.steps:
            print(table(mistake.steps))
        print(f"The program stopped: {mistake}.")
        return 1
    print(table(steps))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
