"""Lists what an installed package brought with it, without importing it."""

from importlib.metadata import distribution

package = distribution("tabulate")
print(package.name, package.version)
print("needs:", package.requires or "nothing")
print("commands it adds:")
for entry in package.entry_points:
    print("  ", entry.name, "runs", entry.value)
print("Python files:")
for path in sorted(package.files, key=str):
    if path.suffix == ".py":
        print("  ", path.as_posix())
early = [str(path) for path in package.files if path.suffix in (".pth", ".start")]
print("files that Python reads whenever it starts:", early or "none")
