import shutil
from pathlib import Path

shutil.copy("letters/reply.txt", "reply_copy.txt")
print("Copied:", Path("reply_copy.txt").exists())

shutil.copytree("letters", "letters_backup")
print("Backup:", sorted(path.name for path in Path("letters_backup").iterdir()))

shutil.move("reply_copy.txt", "letters_backup/old_reply.txt")
print("Moved: ", Path("reply_copy.txt").exists())

shutil.rmtree("letters_backup")
print("Left:  ", Path("letters_backup").exists())
