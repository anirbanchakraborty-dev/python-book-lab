from pathlib import Path

print("Python is working in", Path.cwd())
print("recipe.txt is here:", Path("recipe.txt").exists())
print("menu.txt is here:", Path("menu.txt").exists())
print("kitchen/menu.txt is here:", Path("kitchen/menu.txt").exists())
