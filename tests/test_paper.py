import subprocess
import sys
from pathlib import Path

import pytest

from paper import PaperError, run_paper, table

TOOL = Path(__file__).parent.parent / "tools" / "paper.py"

MULTIPLY = """
1   load 13
2   jump if zero to 10
3   subtract 16
4   store 13
5   load 15
6   add 14
7   store 15
8   load 17
9   jump if zero to 1
10  load 15
11  print
12  stop
13  {count}   (additions still to do)
14  {number}  (number to add)
15  0         (total so far)
16  1
17  0
"""


def printed(text):
    return [step.printed for step in run_paper(text) if step.printed is not None]


@pytest.mark.parametrize("count, number, answer", [(3, 4, 12), (0, 5, 0), (5, 0, 0), (7, 1, 7)])
def test_multiplication(count, number, answer):
    assert printed(MULTIPLY.format(count=count, number=number)) == [answer]


def test_a_step_holds_marker_working_box_and_change():
    steps = run_paper("1 load 4\n2 store 5\n3 stop\n4 9")
    assert (steps[0].marker, steps[0].working, steps[0].changed) == (1, 9, None)
    assert (steps[1].marker, steps[1].working, steps[1].changed) == (2, 9, (5, 9))


def test_a_jump_is_taken_only_when_the_working_box_is_zero():
    taken = run_paper("1 load 5\n2 jump if zero to 4\n3 stop\n4 stop\n5 0")
    passed = run_paper("1 load 5\n2 jump if zero to 4\n3 stop\n4 stop\n5 6")
    assert [s.marker for s in taken] == [1, 2, 4]
    assert [s.marker for s in passed] == [1, 2, 3]


@pytest.mark.parametrize(
    "text, message",
    [
        ("21 stop", "there is no box 21"),
        ("0 stop", "there is no box 0"),
        ("1 load 21", "there is no box 21"),
        ("1 stop\n1 stop", "box 1 is filled twice"),
        ("1 multiply 3", "cannot be read"),
        ("1 load", "cannot be read"),
        ("1 load 2\n2 3", "box 2 holds the number 3, not an instruction"),
        ("1 load 2\n3 stop", "box 2 is empty"),
        ("1 load 2\n2 stop", "box 2 holds an instruction, not a number"),
        ("1 print", "the working box is empty"),
        ("1 load 3\n2 jump if zero to 1\n3 0", "did not stop after 1,000 steps"),
        ("20 stop\n1 load 2\n2 0", "box 2 holds the number 0"),
    ],
)
def test_a_wrong_program_is_refused_with_a_reason(text, message):
    with pytest.raises(PaperError, match=message):
        run_paper(text)


def test_a_program_of_more_than_twenty_boxes_is_refused():
    with pytest.raises(PaperError, match="there is no box 21"):
        run_paper("\n".join(f"{box} stop" for box in range(1, 22)))


def test_running_past_the_last_box_stops():
    with pytest.raises(PaperError, match="there is no box 21"):
        run_paper("1 load 3\n2 jump if zero to 20\n3 0\n20 load 3")


def test_the_steps_before_a_mistake_are_kept():
    with pytest.raises(PaperError) as caught:
        run_paper("1 load 2\n2 3")
    assert [s.marker for s in caught.value.steps] == [1]


def test_the_table_has_one_row_for_each_step():
    rows = table(run_paper("1 load 5\n2 store 6\n3 print\n4 stop\n5 9")).splitlines()
    cells = [[c.strip() for c in row.strip("|").split("|")] for row in rows]
    assert cells[0] == ["Step", "Marker", "Instruction", "Working box", "What happens"]
    assert cells[2:] == [
        ["1", "1", "load 5", "9", ""],
        ["2", "2", "store 6", "9", "box 6 becomes 9"],
        ["3", "3", "print", "9", "9 is printed"],
        ["4", "4", "stop", "9", "the program ends"],
    ]
    assert len({len(row) for row in rows}) == 1


def test_the_command_prints_the_table_then_the_mistake(tmp_path):
    file = tmp_path / "wrong.paper"
    file.write_text("1 load 2\n2 3\n", encoding="utf-8")
    done = subprocess.run([sys.executable, TOOL, file], capture_output=True, text=True)
    assert done.returncode == 1
    assert "| load 2" in done.stdout
    assert done.stdout.endswith("The program stopped: box 2 holds the number 3, not an instruction.\n")
