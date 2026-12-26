"""Puts the date in front of each photograph's name, when --do is given."""

import sys
from datetime import datetime
from pathlib import Path


def plan_names(folder):
    """Return each photograph with its new path. A dated one is left out."""
    plan = []
    for path in sorted(folder.glob("*.jpg")):
        day = f"{datetime.fromtimestamp(path.stat().st_mtime):%Y-%m-%d}"
        if not path.name.startswith(day):
            name = path.name.replace(" ", "-")
            plan.append((path, path.with_name(f"{day}-{name}")))
    return plan


def main(arguments):
    """Print the plan and carry it out if asked."""
    plan = plan_names(Path("downloads"))
    for path, target in plan:
        print(path.name, "->", target.name)
        if target.exists():
            print("  left alone, that name is in use")
        elif arguments == ["--do"]:
            path.rename(target)
            print("  renamed")
    print("Photographs in the plan:", len(plan))


if __name__ == "__main__":
    main(sys.argv[1:])
