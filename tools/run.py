"""Run the book's listings and compare what they print with the saved output.

    uv run tools/run.py <lab>           compare one lab with its saved output
    uv run tools/run.py --all           compare every lab
    uv run tools/run.py <lab> --save    run one lab and save what it prints

Each lab is a folder under labs/ whose lab.toml says what to run. A run happens
in a copy of the lab, so a program that writes files leaves the lab unchanged.
"""

import argparse
import ast
import contextlib
import difflib
import hashlib
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import tomllib
from collections.abc import Iterator
from dataclasses import dataclass, fields
from pathlib import Path, PurePath, PureWindowsPath

ROOT = Path(__file__).resolve().parent.parent
PAPER = Path(__file__).resolve().parent / "paper.py"
VERSION = sys.version_info[:2]
LATEST = (3, 15)
SYSTEMS = {"darwin": "macos", "linux": "linux", "win32": "windows"}
SYSTEM = SYSTEMS.get(sys.platform, sys.platform)
MATCHES = ("exact", "latest", "pattern", "manual")
LONGEST = 60  # seconds one program may take
SERVER_START = 10  # seconds a server may take to print its first line
READER_FOLDER = "/Users/reader/programming"
CACHES = ("__pycache__", ".pytest_cache", ".DS_Store")
NOT_COPIED = ("out", "passed.json", "lab.toml", *CACHES)
NEEDS = {".c": "cc", ".js": "node"}  # what runs a listing in another language
COMPILE = ("cc", "-std=c17", "-Wall", "-Wextra")
CHECKS = ("-g", "-fsanitize=address,undefined", "-fno-sanitize-recover=all")


class LabError(Exception):
    """A lab that is written wrongly, or a run that could not be finished."""


@dataclass(frozen=True)
class Run:
    """One [[run]] table of a lab.toml file."""

    name: str = ""
    file: str = ""
    command: tuple[str, ...] = ()
    args: tuple[str, ...] = ()
    talk: tuple[tuple[str, str], ...] = ()
    exit: int = 0
    match: str = "exact"
    pattern: str = ""
    since: str = ""
    serve: str = ""
    systems: tuple[str, ...] = ()
    steps: tuple[str, ...] = ()
    shadows: bool = False
    checked: bool = False


@dataclass(frozen=True)
class Result:
    """What a run printed, and the exit code it ended with."""

    output: str
    exit: int


# Reading a lab


def load_lab(folder: Path) -> list[Run]:
    """Read lab.toml and check it against the files in the lab."""
    try:
        text = (folder / "lab.toml").read_text(encoding="utf-8")
        tables = tomllib.loads(text).get("run", [])
    except FileNotFoundError:
        raise LabError(f"there is no lab.toml in {folder}") from None
    except tomllib.TOMLDecodeError as error:
        raise LabError(f"lab.toml cannot be read: {error}") from None
    if not tables:
        raise LabError("lab.toml has no runs")
    runs = [read_run(folder, table) for table in tables]
    names = [run.name for run in runs]
    for name in names:
        if names.count(name) > 1:
            raise LabError(f"the run name {name} is used twice")
    check_programs(folder, runs)
    return runs


def read_run(folder: Path, table: dict) -> Run:
    """Turn one table into a Run, refusing anything the runner does not know."""
    name = table.get("name", "")
    if not re.fullmatch(r"[\w-]+", name):
        raise LabError(f"a run needs a name of letters, digits and hyphens, not {name!r}")
    unknown = sorted(set(table) - {field.name for field in fields(Run)})
    if unknown:
        raise LabError(f"{name}: unknown setting {', '.join(unknown)}")
    values = {k: tuple(v) if isinstance(v, list) else v for k, v in table.items()}
    values["talk"] = tuple((prompt, answer) for prompt, answer in table.get("talk", []))
    run = Run(**values)
    if sum(map(bool, (run.file, run.command, run.steps))) != 1:
        raise LabError(f"{name}: give exactly one of file, command and steps")
    if run.match not in MATCHES:
        raise LabError(f"{name}: match cannot be {run.match}")
    if (run.match == "pattern") != bool(run.pattern):
        raise LabError(f'{name}: match = "pattern" and a pattern go together')
    if run.since and not re.fullmatch(r"\d+\.\d+", run.since):
        raise LabError(f"{name}: since cannot be {run.since}")
    for system in run.systems:
        if system not in SYSTEMS.values():
            raise LabError(f"{name}: there is no system called {system}")
    if run.checked and not run.file.endswith(".c"):
        raise LabError(f"{name}: checked is only for a file in C")
    for program_name in named_programs(run):
        if not (folder / program_name).is_file():
            raise LabError(f"{name}: there is no file {program_name}")
    return run


def named_programs(run: Run) -> list[str]:
    """List the programs that a run names."""
    lines = [*run.steps, *([run.serve] if run.serve else [])]
    return [*([run.file] if run.file else []), *(shlex.split(line)[0] for line in lines)]


def lab_files(folder: Path) -> list[Path]:
    """List the lab's own files, without saved output and caches."""
    found = []
    for path in sorted(folder.rglob("*")):
        inside = path.relative_to(folder)
        if inside.parts[0] in ("out", "passed.json") or set(inside.parts) & set(CACHES):
            continue
        if path.is_file():
            found.append(path)
    return found


def module_name(path: Path) -> str:
    """Give the name a program is imported by."""
    return path.parent.name if path.stem in ("__init__", "__main__") else path.stem


def imports(path: Path) -> set[str]:
    """List every name that a program's import statements mention."""
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError:  # some listings show a syntax error on purpose
        return set()
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(part for alias in node.names for part in alias.name.split("."))
        elif isinstance(node, ast.ImportFrom):
            names.update((node.module or "").split("."))
            names.update(alias.name for alias in node.names)
    return names


def check_programs(folder: Path, runs: list[Run]) -> None:
    """Refuse a program that hides a standard module, or that nothing runs."""
    suffixes = (".py", ".paper", *NEEDS)
    programs = [p for p in lab_files(folder) if p.suffix in suffixes]
    python = [p for p in programs if p.suffix == ".py"]
    if not any(run.shadows for run in runs):
        for path in python:
            if module_name(path) in sys.stdlib_module_names:
                raise LabError(f"{path.name} has the name of a standard module")
    named = {name for run in runs for name in named_programs(run)}
    words = {word for run in runs for word in run.command}
    parts = {part for word in words for part in word.split(".")}
    for path in programs:
        inside = path.relative_to(folder).as_posix()
        tested = "pytest" in words and re.fullmatch(r"test_.*|conftest", path.stem)
        used = inside in named | words or module_name(path) in parts or tested
        if path.suffix in NEEDS:  # a C file may share its name with a Python one
            used = inside in named
        elif not used:
            others = [other for other in python if other != path]
            used = any(module_name(path) in imports(other) for other in others)
        if not used:
            raise LabError(f"no run uses {inside}")


# The transcript


def follow(raw: str, talk: list[tuple[str, str]]) -> tuple[str, list[tuple[str, str]]]:
    """Put each answer after its prompt, and give back the answers not reached."""
    text = ""
    for number, (prompt, answer) in enumerate(talk):
        before, found, raw_after = raw.partition(prompt)
        if not found:
            return text + raw, list(talk[number:])
        text += f"{before}{prompt}{answer}\n"
        raw = raw_after
    return text + raw, []


def transcript(raw: str, talk: list[tuple[str, str]]) -> str:
    """Show a run as a terminal shows it, with the typed answers in place."""
    text, left = follow(raw, talk)
    if left:
        raise LabError(f"the prompt {left[0][0]!r} never appeared")
    return text


def hide_interpreter(text: str) -> str:
    """Name the interpreter as a reader types it when it cannot open a file."""
    return re.sub(r"(?m)^.+(?=: can't open file ')", "python3", text)


def hide_folder(text: str, folder: PurePath) -> str:
    """Replace the folder a run used with the reader's folder."""
    windows = isinstance(folder, PureWindowsPath)
    separator = r"[\\/]" if windows else "/"
    spellings = {str(folder), folder.as_posix(), str(folder).replace("\\", "\\\\")}
    longest_first = sorted(spellings, key=len, reverse=True)
    pattern = (
        f"(?:{'|'.join(map(re.escape, longest_first))})"
        rf"(?![\w-])((?:{separator}+[\w.-]+)*)"
    )

    def reader_path(found: re.Match) -> str:
        return READER_FOLDER + re.sub(f"{separator}+", "/", found[1])

    # The debugger prints a Windows path in small letters.
    return re.sub(pattern, reader_path, text, flags=re.IGNORECASE if windows else 0)


# Running


def run_one(folder: Path, run: Run) -> Result:
    """Run one entry in a copy of the lab and return what the reader would see."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temporary:
        place = Path(temporary).resolve() / "programming"
        shutil.copytree(folder, place, ignore=shutil.ignore_patterns(*NOT_COPIED))
        output, code, left = "", 0, list(run.talk)
        with server(place, run):
            for command in commands(run, place):
                raw, code = start(command, place, left, run.name)
                text, left = follow(raw, left)
                output += text
                if code:
                    break
        if left:
            raise LabError(
                f"{run.name}: the prompt {left[0][0]!r} never appeared in\n{output}"
            )
        return Result(hide_interpreter(hide_folder(output, place)), code)


def commands(run: Run, place: Path) -> list[list[str]]:
    """List the commands of a run, in order."""
    if run.command:
        return [[sys.executable, *run.command, *run.args]]
    steps = [[run.file, *run.args]] if run.file else map(shlex.split, run.steps)
    found = []
    for words in steps:
        if words[0].endswith(".c"):
            built = str((place / words[0]).with_suffix(".exe"))
            checks = CHECKS if run.checked else ()
            found.append([*COMPILE, *checks, words[0], "-o", built])
            found.append([built, *words[1:]])
        else:
            found.append(program(words))
    return found


def program(words: list[str]) -> list[str]:
    """Give a program to Python, to the paper computer or to Node."""
    if words[0].endswith(".js"):
        return ["node", *words]
    paper = [str(PAPER)] if words[0].endswith(".paper") else []
    return [sys.executable, *paper, *words]


def environment() -> dict[str, str]:
    """Return settings that make a program print the same on every computer."""
    # pytest prints longer summary lines when CI or BUILD_NUMBER is set.
    left_out = ("FORCE_COLOR", "PYTHON_COLORS", "CI", "BUILD_NUMBER")
    kept = {k: v for k, v in os.environ.items() if k not in left_out}
    return kept | {
        "PYTHONUNBUFFERED": "1",
        "NO_COLOR": "1",
        "PYTHONUTF8": "1",
        "COLUMNS": "80",
        # The checkers of a C program end it in the same way on every system.
        "ASAN_OPTIONS": "abort_on_error=0",
        "UBSAN_OPTIONS": "abort_on_error=0",
    }


def start(
    command: list[str], place: Path, talk: list[tuple[str, str]], name: str
) -> tuple[str, int]:
    """Run one command to its end and return its output and exit code."""
    # A program can start others, and those would keep the output open after it
    # is stopped, so it gets a group of its own and the whole group is stopped.
    process = subprocess.Popen(
        command,
        cwd=place,
        env=environment(),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
        start_new_session=os.name == "posix",
    )
    typed = "".join(f"{answer}\n" for _, answer in talk)
    try:
        printed, _ = process.communicate(typed, timeout=LONGEST)
    except subprocess.TimeoutExpired:
        stop_all(process)
        seconds = "1 second" if LONGEST == 1 else f"{LONGEST} seconds"
        raise LabError(f"{name}: still running after {seconds}") from None
    return printed, process.returncode


def stop_all(process: subprocess.Popen) -> None:
    """Stop a program and every program that it has started."""
    if os.name == "posix":
        with contextlib.suppress(ProcessLookupError):
            os.killpg(process.pid, signal.SIGKILL)
    else:
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(process.pid)],
            capture_output=True,
            check=False,
        )
    process.kill()
    process.wait()


@contextlib.contextmanager
def server(place: Path, run: Run) -> Iterator[None]:
    """Keep the run's server going, if it has one, while the run happens."""
    if not run.serve:
        yield
        return
    process = subprocess.Popen(
        program(shlex.split(run.serve)),
        cwd=place,
        env=environment(),
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
    )
    printed = threading.Event()

    def listen() -> None:
        for _ in process.stdout:
            printed.set()

    listener = threading.Thread(target=listen, daemon=True)
    listener.start()
    try:
        if not printed.wait(SERVER_START):
            raise LabError(f"{run.name}: {run.serve} printed nothing, so it never started")
        yield
    finally:
        process.kill()
        process.wait()
        listener.join(timeout=5)
        process.stdout.close()


# Comparing and saving


def skipped(run: Run) -> str:
    """Say why this computer does not try a run, or return an empty string."""
    if run.systems and SYSTEM not in run.systems:
        return f"only for {', '.join(run.systems)}"
    if run.since and VERSION < tuple(map(int, run.since.split("."))):
        return f"needs Python {run.since}"
    for name in named_programs(run):
        tool = NEEDS.get(Path(name).suffix)
        if tool and not shutil.which(tool):
            return f"needs {tool}, which is not on this computer"
    return ""


def error_name(text: str) -> str:
    """Return the exception's name from the last line of an error message."""
    lines = text.strip().splitlines()
    found = re.match(r"[\w.]+", lines[-1]) if lines else None
    return found[0] if found else ""


def difference(run: Run, result: Result, saved: str) -> str:
    """Compare a result with the saved output, and return what differs."""
    if run.match == "pattern":
        return ""  # check_result has already compared it with the pattern
    if run.match == "latest" and VERSION != LATEST:
        if not run.exit or error_name(result.output) == error_name(saved):
            return ""
    lines = difflib.unified_diff(
        saved.splitlines(), result.output.splitlines(), "saved", "new", lineterm=""
    )
    return "\n".join(lines) or ("" if saved == result.output else "the last line end differs")


def check_result(run: Run, result: Result) -> str:
    """Check what can be judged without the saved output."""
    if result.exit != run.exit:
        return f"{run.name}: exit code {result.exit}, not {run.exit}\n{result.output}"
    if run.match == "pattern" and not re.fullmatch(run.pattern, result.output.strip()):
        return f"{run.name}: the output does not fit the pattern\n{result.output}"
    return ""


def sha256(path: Path) -> str:
    """Return the SHA-256 hash of a file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fingerprints(folder: Path, paths: list[Path]) -> dict[str, str]:
    """Map each file, named from the repository's root, to its hash."""
    root = folder.parent.parent
    return {path.relative_to(root).as_posix(): sha256(path) for path in paths}


def out_files(folder: Path) -> list[Path]:
    """List the saved output files."""
    return sorted((folder / "out").glob("*.txt"))


def check_lab(folder: Path, save: bool) -> bool:
    """Run a whole lab, print the verdict and return whether it passed."""
    record = folder / "passed.json"
    problems, results = [], {}
    try:
        runs = load_lab(folder)
        # Taken before the first run, so that a file edited meanwhile is noticed.
        hashes = fingerprints(folder, lab_files(folder))
    except LabError as error:
        problems, runs, hashes = [str(error)], [], {}
    for run in runs:
        out = folder / "out" / f"{run.name}.txt"
        why = "run by hand" if run.match == "manual" else skipped(run)
        if why:
            print(f"  {run.name}: skipped, {why}")
        if (why or not save) and not out.is_file():
            problems.append(f"{run.name}: there is no saved output {out.name}")
            continue
        if why:
            continue
        try:
            result = run_one(folder, run)
        except LabError as error:
            problems.append(str(error))
            continue
        problem = check_result(run, result)
        if not problem and not save:
            problem = difference(run, result, out.read_text(encoding="utf-8"))
            problem = problem and f"{run.name}: the output has changed\n{problem}"
        if problem:
            problems.append(problem)
        results[run.name] = result.output
    if not problems and save:
        write_output(folder, runs, results)
        files = hashes | fingerprints(folder, out_files(folder))
        text = json.dumps({"files": dict(sorted(files.items()))}, indent=2)
        record.write_text(text + "\n", encoding="utf-8", newline="\n")
    elif not problems:
        problems = stale(record, hashes | fingerprints(folder, out_files(folder)))
    if problems:
        record.unlink(missing_ok=True)
    print(f"{folder.name}: {'failed' if problems else 'passed'}", flush=True)
    for problem in problems:
        print("  " + problem.rstrip().replace("\n", "\n  "))
    return not problems


def write_output(folder: Path, runs: list[Run], results: dict[str, str]) -> None:
    """Save each run's output, and delete the output of runs that are gone."""
    (folder / "out").mkdir(exist_ok=True)
    for path in out_files(folder):
        if path.stem not in {run.name for run in runs}:
            path.unlink()
    for name, output in results.items():
        path = folder / "out" / f"{name}.txt"
        path.write_text(output, encoding="utf-8", newline="\n")


def stale(record: Path, hashes: dict[str, str]) -> list[str]:
    """Name the files that differ from the record of the last saved run."""
    try:
        files = json.loads(record.read_text(encoding="utf-8"))["files"]
    except FileNotFoundError:
        return ["there is no passed.json, so run the lab with --save"]
    changed = sorted(k for k in files | hashes if files.get(k) != hashes.get(k))
    if not changed:
        return []
    return [f"changed since the last --save: {', '.join(changed)}"]


def main(argv: list[str]) -> int:
    """Run the labs the command line names and return the exit code."""
    parser = argparse.ArgumentParser(description="Run the book's listings.")
    parser.add_argument("lab", nargs="?", help="a folder under labs/, by name or path")
    parser.add_argument("--all", action="store_true", help="run every lab")
    parser.add_argument("--save", action="store_true", help="save what the runs print")
    options = parser.parse_args(argv)
    if bool(options.lab) == options.all:
        parser.error("name one lab, or give --all")
    if options.save and os.environ.get("CI"):
        print("--save is for the author's computer, and never for an automatic check")
        return 2
    if options.save and VERSION != LATEST:
        print(f"--save needs Python {'.'.join(map(str, LATEST))}")
        return 2
    if options.all:
        folders = sorted(path for path in (ROOT / "labs").iterdir() if path.is_dir())
    else:
        named = ROOT / "labs" / options.lab
        folders = [(named if named.is_dir() else Path(options.lab)).resolve()]
        if not folders[0].is_dir():
            print(f"there is no lab called {options.lab}")
            return 1
    verdicts = [check_lab(folder, options.save) for folder in folders]
    return 0 if all(verdicts) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
