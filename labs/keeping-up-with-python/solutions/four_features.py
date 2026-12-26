"""Tries four features whose first version was looked up."""

FEATURES = [
    ("3.9", "str.removeprefix()", "'Dr. Rao'.removeprefix('Dr. ')"),
    ("3.10", "match", "match 5:\n    case 5:\n        pass"),
    ("3.11", "tomllib", "import tomllib"),
    ("3.12", "itertools.batched()", "from itertools import batched"),
]
for arrived, name, text in FEATURES:
    try:
        exec(text, {})
    except (SyntaxError, ImportError, NameError, AttributeError) as error:
        print(f"{arrived}  {name}: no, {type(error).__name__}")
    else:
        print(f"{arrived}  {name}: yes")
