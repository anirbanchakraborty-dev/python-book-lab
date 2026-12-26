"""Tests for the runner. Each one builds a small lab and runs real programs in it."""

import json
import shutil
import sys
import textwrap
import time
from pathlib import PurePosixPath, PureWindowsPath

import pytest

import run
from run import LabError, hide_folder, hide_interpreter, load_lab, main, run_one, transcript


@pytest.fixture(autouse=True)
def on_the_newest_version(monkeypatch):
    """Judge every lab as the newest Python does, whichever version runs the tests."""
    monkeypatch.setattr(run, "VERSION", run.LATEST)
    monkeypatch.delenv("CI", raising=False)


@pytest.fixture
def lab(tmp_path):
    """Return a function that writes a lab and gives back its folder."""
    folder = tmp_path / "labs" / "tea"

    def make(toml, **files):
        for name, text in files.items():
            path = folder / (name.replace("__", "/") + ".py")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(textwrap.dedent(text), encoding="utf-8")
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "lab.toml").write_text(textwrap.dedent(toml), encoding="utf-8")
        return folder

    return make


def saved(folder, name):
    return (folder / "out" / f"{name}.txt").read_text(encoding="utf-8")


# The transcript


def test_answers_appear_after_their_prompts():
    raw = "Name: Age: Asha is 31\n"
    talk = [("Name: ", "Asha"), ("Age: ", "31")]
    assert transcript(raw, talk) == "Name: Asha\nAge: 31\nAsha is 31\n"


def test_a_prompt_that_never_appears_fails():
    with pytest.raises(LabError, match="Age: "):
        transcript("Name: Asha\n", [("Name: ", "Asha"), ("Age: ", "31")])


def test_folder_is_replaced_on_every_system():
    for folder, sep in (
        (PurePosixPath("/tmp/lab"), "/"),
        (PureWindowsPath("C:\\lab"), "\\"),
    ):
        line = f'  File "{folder}{sep}ask.py", line 2\n'
        assert hide_folder(line, folder) == (
            '  File "/Users/reader/programming/ask.py", line 2\n'
        )


def test_a_folder_inside_the_lab_is_written_one_way():
    line = "C:\\lab\\data\\names.txt and C:\\\\lab\\\\data\\\\names.txt\n"
    path = "/Users/reader/programming/data/names.txt"
    assert hide_folder(line, PureWindowsPath("C:\\lab")) == f"{path} and {path}\n"


def test_the_debugger_may_print_a_windows_folder_in_small_letters():
    line = "> c:\\lab\\ask.py(4)average()\n"
    path = "/Users/reader/programming/ask.py"
    assert hide_folder(line, PureWindowsPath("C:\\Lab")) == f"> {path}(4)average()\n"


def test_a_longer_folder_name_is_left_alone():
    line = "/tmp/labour/ask.py\n"
    assert hide_folder(line, PurePosixPath("/tmp/lab")) == line


@pytest.mark.parametrize("path", ["/opt/python/bin/python3.15", "C:\\Py\\python.exe"])
def test_the_interpreter_is_named_as_the_reader_types_it(path):
    line = f"{path}: can't open file 'cup.py': [Errno 2] No such file or directory\n"
    assert hide_interpreter(line).startswith("python3: can't open file 'cup.py'")


# Reading lab.toml


@pytest.mark.parametrize(
    "toml, message",
    [
        ('[[run]]\nname = "a"\n', "exactly one"),
        ('[[run]]\nname = "a"\nfile = "a.py"\nsteps = ["a.py"]\n', "exactly one"),
        ('[[run]]\nname = "a"\nfile = "b.py"\n', "b.py"),
        ('[[run]]\nname = "a"\nfile = "a.py"\nspeed = 3\n', "speed"),
        ('[[run]]\nname = "a"\nfile = "a.py"\nmatch = "near"\n', "near"),
        ('[[run]]\nname = "a"\nfile = "a.py"\nmatch = "pattern"\n', "pattern"),
        ('[[run]]\nname = "a"\nfile = "a.py"\nsystems = ["mac"]\n', "mac"),
        ('[[run]]\nname = "a"\nfile = "a.py"\n' * 2, "twice"),
        ("", "no runs"),
    ],
)
def test_a_wrong_lab_file_is_refused(lab, toml, message):
    with pytest.raises(LabError, match=message):
        load_lab(lab(toml, a="print(1)\n"))


def test_a_listing_named_after_a_standard_module_is_refused(lab):
    toml = '[[run]]\nname = "random"\nfile = "random.py"\n'
    with pytest.raises(LabError, match="random"):
        load_lab(lab(toml, random="print(1)\n"))
    load_lab(lab(toml + "shadows = true\n", random="print(1)\n"))


def test_a_program_that_no_run_uses_is_refused(lab):
    toml = '[[run]]\nname = "a"\nfile = "a.py"\n'
    with pytest.raises(LabError, match="spare.py"):
        load_lab(lab(toml, a="import helper\n", helper="x = 1\n", spare="print(1)\n"))


# Running


def test_a_program_gets_its_arguments_and_answers(lab):
    folder = lab(
        """
        [[run]]
        name = "hello"
        file = "hello.py"
        args = ["Good day"]
        talk = [["Name: ", "Zoë"]]
        """,
        hello="import sys\nprint(sys.argv[1], input('Name: '))\n",
    )
    result = run_one(folder, load_lab(folder)[0])
    assert result.output == "Name: Zoë\nGood day Zoë\n"
    assert result.exit == 0


def test_an_error_message_names_the_readers_folder(lab):
    folder = lab(
        '[[run]]\nname = "half"\nfile = "half.py"\nexit = 1\n', half="print(1 / 0)\n"
    )
    result = run_one(folder, load_lab(folder)[0])
    assert 'File "/Users/reader/programming/half.py", line 1' in result.output
    assert result.output.endswith("ZeroDivisionError: division by zero\n")
    assert result.exit == 1


def test_a_command_is_given_to_the_same_python(lab):
    folder = lab(
        '[[run]]\nname = "v"\ncommand = ["-c", "import sys; print(sys.prefix)"]\n'
    )
    assert run_one(folder, load_lab(folder)[0]).output == sys.prefix + "\n"


def test_steps_share_one_folder_and_the_answers(lab):
    folder = lab(
        """
        [[run]]
        name = "keep"
        steps = ["keep.py", "show.py twice"]
        talk = [["Note: ", "tea"], ["Mark: ", "!"]]
        """,
        keep="open('note.txt', 'w').write(input('Note: '))\n",
        show="import sys\nprint(open('note.txt').read(), sys.argv[1], input('Mark: '))\n",
    )
    result = run_one(folder, load_lab(folder)[0])
    assert result.output == "Note: tea\nMark: !\ntea twice !\n"
    assert not (folder / "note.txt").exists()


def test_a_step_that_fails_ends_the_run(lab):
    folder = lab(
        '[[run]]\nname = "s"\nsteps = ["bad.py", "good.py"]\n',
        bad="raise SystemExit(3)\n",
        good="print('never')\n",
    )
    result = run_one(folder, load_lab(folder)[0])
    assert (result.output, result.exit) == ("", 3)


def test_a_paper_program_is_followed_step_by_step(lab):
    folder = lab('[[run]]\nname = "p"\nfile = "p.paper"\n')
    (folder / "p.paper").write_text("1 load 4\n2 print\n3 stop\n4 7\n", encoding="utf-8")
    output = run_one(folder, load_lab(folder)[0]).output
    assert output.startswith("| Step")
    assert len(output.splitlines()) == 5


needs_cc = pytest.mark.skipif(not shutil.which("cc"), reason="no C compiler")
needs_node = pytest.mark.skipif(not shutil.which("node"), reason="no node")
C_PROGRAM = """#include <stdio.h>

int main(int count, char *words[])
{
    int cards[3] = {5, 8, 2};
    printf("%s %d\\n", words[1], cards[count]);
    return 0;
}
"""


@needs_cc
def test_a_c_program_is_compiled_and_run(lab):
    folder = lab('[[run]]\nname = "c"\nfile = "c.c"\nargs = ["two"]\n')
    (folder / "c.c").write_text(C_PROGRAM, encoding="utf-8")
    result = run_one(folder, load_lab(folder)[0])
    assert (result.output, result.exit) == ("two 2\n", 0)
    assert sorted(path.name for path in folder.iterdir()) == ["c.c", "lab.toml"]


@needs_cc
def test_a_c_program_that_does_not_compile_is_not_run(lab):
    folder = lab('[[run]]\nname = "c"\nfile = "c.c"\nexit = 1\n')
    (folder / "c.c").write_text("int main(void) { return x; }\n", encoding="utf-8")
    result = run_one(folder, load_lab(folder)[0])
    assert result.exit == 1
    assert "error" in result.output


@needs_cc
@pytest.mark.skipif(sys.platform == "win32", reason="the checkers are not there")
def test_a_checked_c_program_stops_past_the_end(lab):
    toml = '[[run]]\nname = "c"\nfile = "c.c"\nargs = ["a", "b"]\nchecked = true\n'
    folder = lab(toml)
    (folder / "c.c").write_text(C_PROGRAM, encoding="utf-8")
    result = run_one(folder, load_lab(folder)[0])
    assert result.exit == 1
    assert "index 3 out of bounds" in result.output


def test_only_a_c_file_can_be_checked(lab):
    toml = '[[run]]\nname = "a"\nfile = "a.py"\nchecked = true\n'
    with pytest.raises(LabError, match="only for a file in C"):
        load_lab(lab(toml, a="print(1)\n"))


@needs_node
def test_a_javascript_program_is_given_to_node(lab):
    folder = lab('[[run]]\nname = "js"\nfile = "js.js"\nargs = ["Zoë"]\n')
    text = "console.log(process.argv[2], 1 + 1);\n"
    (folder / "js.js").write_text(text, encoding="utf-8")
    assert run_one(folder, load_lab(folder)[0]).output == "Zoë 2\n"


@pytest.mark.parametrize("name, tool", [("one.c", "cc"), ("one.js", "node")])
def test_a_language_that_is_not_there_is_skipped(lab, monkeypatch, capsys, name, tool):
    folder = lab(f'[[run]]\nname = "one"\nfile = "{name}"\n')
    (folder / name).write_text("", encoding="utf-8")
    (folder / "out").mkdir()
    (folder / "out" / "one.txt").write_text("1\n")
    monkeypatch.setattr(run.shutil, "which", lambda tool: None)
    assert main([str(folder), "--save"]) == 0
    assert main([str(folder)]) == 0
    assert f"skipped, needs {tool}" in capsys.readouterr().out


def test_a_c_file_that_no_run_uses_is_refused_beside_a_python_one(lab):
    folder = lab(ONE, one="print(1)\n")
    (folder / "one.c").write_text("", encoding="utf-8")
    with pytest.raises(LabError, match="one.c"):
        load_lab(folder)


def test_input_with_no_answer_fails_and_does_not_wait(lab):
    folder = lab('[[run]]\nname = "ask"\nfile = "ask.py"\n', ask="input('Name: ')\n")
    start = time.monotonic()
    assert main([str(folder), "--save"]) == 1
    assert time.monotonic() - start < 20


def test_a_program_that_never_ends_is_stopped(lab, monkeypatch):
    monkeypatch.setattr(run, "LONGEST", 1)
    folder = lab('[[run]]\nname = "on"\nfile = "on.py"\n', on="while True: pass\n")
    with pytest.raises(LabError, match="1 second"):
        run_one(folder, load_lab(folder)[0])


def test_a_program_left_running_by_another_is_stopped_too(lab, monkeypatch):
    monkeypatch.setattr(run, "LONGEST", 1)
    folder = lab(
        '[[run]]\nname = "on"\nfile = "on.py"\n',
        on="""
            import subprocess, sys
            subprocess.run([sys.executable, "-c", "import time; time.sleep(30)"])
            """,
    )
    began = time.monotonic()
    with pytest.raises(LabError, match="1 second"):
        run_one(folder, load_lab(folder)[0])
    assert time.monotonic() - began < 15


def test_a_server_is_stopped_even_when_the_run_fails(lab, tmp_path):
    beats = tmp_path / "beats.txt"
    folder = lab(
        '[[run]]\nname = "ask"\nfile = "ask.py"\nserve = "beat.py"\n',
        ask="raise SystemExit(1)\n",
        beat=f"""
            import time
            print("ready")
            while True:
                with open({str(beats)!r}, "a") as f:
                    f.write("x")
                time.sleep(0.05)
            """,
    )
    assert main([str(folder), "--save"]) == 1
    count = beats.stat().st_size if beats.exists() else 0
    time.sleep(0.5)
    assert (beats.stat().st_size if beats.exists() else 0) == count


# Saving and comparing

ONE = '[[run]]\nname = "one"\nfile = "one.py"\n'


def test_save_then_compare(lab, capsys):
    folder = lab(ONE, one="print(1)\n")
    assert main([str(folder), "--save"]) == 0
    assert saved(folder, "one") == "1\n"
    files = json.loads((folder / "passed.json").read_text())["files"]
    assert sorted(files) == [
        "labs/tea/lab.toml",
        "labs/tea/one.py",
        "labs/tea/out/one.txt",
    ]
    assert files["labs/tea/one.py"] == run.sha256(folder / "one.py")
    assert main([str(folder)]) == 0


def test_a_wrong_exit_code_fails(lab, capsys):
    folder = lab(ONE, one="raise SystemExit(2)\n")
    assert main([str(folder), "--save"]) == 1
    assert "exit code 2" in capsys.readouterr().out
    assert not (folder / "out" / "one.txt").exists()


def test_changed_output_fails_prints_the_difference_and_removes_the_record(lab, capsys):
    folder = lab(ONE, one="print('green tea')\n")
    main([str(folder), "--save"])
    (folder / "one.py").write_text("print('black tea')\n")
    assert main([str(folder)]) == 1
    text = capsys.readouterr().out
    assert "-green tea" in text and "+black tea" in text
    assert not (folder / "passed.json").exists()


def test_a_changed_program_with_the_same_output_must_be_saved_again(lab, capsys):
    folder = lab(ONE, one="print(1)\n")
    main([str(folder), "--save"])
    (folder / "one.py").write_text("print(2 - 1)\n")
    assert main([str(folder)]) == 1
    assert "--save" in capsys.readouterr().out


def test_output_of_a_run_that_is_gone_is_removed(lab):
    folder = lab(ONE, one="print(1)\n")
    main([str(folder), "--save"])
    (folder / "out" / "old.txt").write_text("old\n")
    assert main([str(folder), "--save"]) == 0
    assert not (folder / "out" / "old.txt").exists()


def test_a_program_that_appends_prints_the_same_twice(lab):
    folder = lab(
        ONE,
        one="""
            with open("log.txt", "a") as f:
                f.write("x")
            print(open("log.txt").read())
            """,
    )
    assert main([str(folder), "--save"]) == 0
    assert main([str(folder)]) == 0


def test_latest_is_judged_loosely_on_an_older_version(lab, monkeypatch):
    folder = lab(ONE + 'match = "latest"\n', one="print(1)\n")
    main([str(folder), "--save"])
    record = folder / "passed.json"
    out = folder / "out" / "one.txt"
    out.write_text("another wording\n")
    files = json.loads(record.read_text())
    files["files"]["labs/tea/out/one.txt"] = run.sha256(out)
    record.write_text(json.dumps(files))
    monkeypatch.setattr(run, "VERSION", (3, 12))
    assert main([str(folder)]) == 0
    monkeypatch.setattr(run, "VERSION", run.LATEST)
    assert main([str(folder)]) == 1


def test_an_error_run_on_an_older_version_must_raise_the_same_exception(lab, monkeypatch):
    toml = ONE + 'match = "latest"\nexit = 1\n'
    folder = lab(toml, one="int('x')\n")
    main([str(folder), "--save"])
    monkeypatch.setattr(run, "VERSION", (3, 12))
    assert main([str(folder)]) == 0
    out = folder / "out" / "one.txt"
    out.write_text(out.read_text().replace("ValueError", "TypeError"))
    assert main([str(folder)]) == 1


def test_a_pattern_stands_for_a_timing(lab):
    toml = ONE + "match = \"pattern\"\npattern = 'took \\d+\\.\\d+ s'\n"
    code = "import time\nprint(f'took {time.perf_counter()} s')\n"
    folder = lab(toml, one=code)
    assert main([str(folder), "--save"]) == 0
    assert main([str(folder)]) == 0


def test_a_manual_run_is_left_as_it_was_written(lab, capsys):
    folder = lab('[[run]]\nname = "pip"\ncommand = ["-c", "1/0"]\nmatch = "manual"\n')
    assert main([str(folder), "--save"]) == 1
    (folder / "out").mkdir(exist_ok=True)
    (folder / "out" / "pip.txt").write_text("Successfully installed\n")
    assert main([str(folder), "--save"]) == 0
    assert saved(folder, "pip") == "Successfully installed\n"


def test_a_run_for_a_newer_version_is_skipped(lab, monkeypatch, capsys):
    folder = lab(ONE + 'since = "3.15"\n', one="print(1)\n")
    main([str(folder), "--save"])
    (folder / "out" / "one.txt").write_text("1\n", newline="\n")
    monkeypatch.setattr(run, "VERSION", (3, 14))
    monkeypatch.setattr(run, "run_one", None)
    assert main([str(folder)]) == 0
    assert "skipped" in capsys.readouterr().out


def test_a_run_for_another_system_is_skipped(lab, monkeypatch):
    other = "linux" if run.SYSTEM != "linux" else "windows"
    folder = lab(ONE + f'systems = ["{other}"]\n', one="raise SystemExit(9)\n")
    (folder / "out").mkdir()
    (folder / "out" / "one.txt").write_text("1\n")
    assert main([str(folder), "--save"]) == 0
    assert saved(folder, "one") == "1\n"


def test_save_is_refused_on_github(lab, monkeypatch, capsys):
    folder = lab(ONE, one="print(1)\n")
    monkeypatch.setenv("CI", "true")
    assert main([str(folder), "--save"]) == 2
    assert not (folder / "out").exists()


def test_save_is_refused_on_an_older_version(lab, monkeypatch):
    folder = lab(ONE, one="print(1)\n")
    monkeypatch.setattr(run, "VERSION", (3, 14))
    assert main([str(folder), "--save"]) == 2


def test_all_runs_every_lab_and_one_bad_lab_fails(lab, tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(run, "ROOT", tmp_path)
    folder = lab(ONE, one="print(1)\n")
    assert main(["tea", "--save"]) == 0
    assert main(["--all"]) == 0
    (tmp_path / "labs" / "bad").mkdir()
    assert main(["--all"]) == 1
    text = capsys.readouterr().out
    assert "tea: passed" in text and "bad: failed" in text


def test_a_lab_that_is_not_there_is_named(capsys):
    assert main(["no-such-lab"]) == 1
    assert "no-such-lab" in capsys.readouterr().out
