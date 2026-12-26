"""Shows the parts of a stored password, with salts fixed for the page.

A real program never fixes a salt. passwords.py makes a new one each time.
"""

from passwords import slow_hash

for name, salt in [("anna", bytes(range(16))), ("maya", bytes(range(16, 32)))]:
    print(name)
    print("   password  sunshine")
    print("   salt     ", salt.hex())
    print("   hash     ", slow_hash("sunshine", salt).hex()[:32] + "...")
