from importlib.metadata import PackageNotFoundError, version

with open("requirements.txt", encoding="utf-8") as file:
    for line in file:
        name, _, wanted = line.strip().partition("==")
        try:
            found = version(name)
        except PackageNotFoundError:
            print(f"{name}: not installed")
            continue
        verdict = "as the file says" if found == wanted else f"the file says {wanted}"
        print(f"{name} {found}: {verdict}")
