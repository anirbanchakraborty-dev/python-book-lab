<div align="center">

<a href="https://dranirbanchakraborty.com/learn/programming-in-python"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/anirbanchakraborty-dev/anirbanchakraborty-dev/output/repo-python-book-lab-banner-dark.svg"><img alt="python-book-lab, the programs of the book Programming in Python, with the saved output of every run. Beside the description, a table follows a four-step program on the paper computer: load 5 puts 7 in the working box, add 6 makes it 15, print prints 15, and stop ends the program." src="https://raw.githubusercontent.com/anirbanchakraborty-dev/anirbanchakraborty-dev/output/repo-python-book-lab-banner-light.svg" width="100%"></picture></a>

[What is here](#what-is-here) · [Run a listing](#run-a-listing) · [The paper computer](#the-paper-computer) · [How the output is checked](#how-the-output-is-checked) · [License](#license)

</div>

This repository holds the programs of *Programming in Python*, a free online book that starts with how a computer works and assumes no earlier programming. Every output printed in the book is saved here by the program that produced it, so a page never shows a result that was typed by hand. The book is still being written, and a lab is added with each chapter that needs one.

## What is here

Each folder under `labs/` belongs to one chapter and has the same name as the chapter's web address.

```text
labs/<chapter>/
  lab.toml       what to run, and what to type when a program asks
  *.py, *.paper  the listings, and *.c and *.js in the chapter on other languages
  solutions/     answers to the exercises
  data/          input files, where there are any
  out/           the saved output, one file for each run
  passed.json    a hash of every file, written only when every run passes
```

## Run a listing

A listing needs only Python 3.12 or later, and it is run from its own folder with `python name.py`, or `python3 name.py` on macOS and Linux. The output in the book comes from Python 3.15, so the wording of an error message may differ slightly on an earlier version.

The checks use [uv](https://docs.astral.sh/uv/), which installs the six packages that the chapters use: tabulate, mypy, ruff, NumPy, Matplotlib and pytest, which also tests the runner.

```bash
uv run pytest
uv run tools/run.py --all
uv run tools/run.py how-the-processor-runs-instructions
```

The first command tests the runner, the second runs every lab, and the third runs one lab.

One chapter sets Python beside C and JavaScript. Its C programs are compiled with `cc` and its JavaScript programs run with `node`, and the runner skips them, with a message, on a computer that has neither.

## The paper computer

Part I of the book teaches no programming language yet. Its own programs are written for a small computer that can be worked by hand, with twenty numbered memory boxes, one working box and seven instructions. The book needs only pencil and paper, but a reader who writes a program and wants to check it can save it in a text file and give it to `tools/paper.py`.

```bash
python tools/paper.py labs/how-the-processor-runs-instructions/add.paper
```

The tool prints one table row for each step.

```text
| Step | Marker | Instruction | Working box | What happens     |
| ---- | ------ | ----------- | ----------- | ---------------- |
| 1    | 1      | load 5      | 7           |                  |
| 2    | 2      | add 6       | 15          |                  |
| 3    | 3      | print       | 15          | 15 is printed    |
| 4    | 4      | stop        | 15          | the program ends |
```

## How the output is checked

```mermaid
flowchart LR
  A[lab.toml and the listings] --> B[run in a copy of the lab]
  B --> C{same as out/?}
  C -->|yes| D[the lab passes]
  C -->|no| E[the difference is printed]
```

The runner copies a lab to a temporary folder, runs each program there, types the answers listed in `lab.toml` and compares what is printed with the file in `out/`. The name of the temporary folder is replaced with `/Users/reader/programming`, and an answer is shown after its prompt as it would be in a terminal. With `--save`, which works only on Python 3.15, the output is written to `out/` instead and the hashes are recorded in `passed.json`.

A workflow on GitHub runs the same comparison on Linux, macOS and Windows with Python 3.12, 3.13, 3.14 and 3.15.

## License

The programs are released under the [MIT license](LICENSE).
