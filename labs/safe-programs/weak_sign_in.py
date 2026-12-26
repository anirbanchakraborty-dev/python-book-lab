"""Exercise: finds a member by name and code. What is weak?"""

import sqlite3

members = sqlite3.connect(":memory:")
members.execute("CREATE TABLE member (name TEXT, code TEXT)")
members.execute("INSERT INTO member VALUES ('Anna', 'k7mp2')")


def sign_in(name, code):
    query = f"SELECT name FROM member WHERE name = '{name}' AND code = '{code}'"
    return members.execute(query).fetchone()


for name, code in [("Anna", "k7mp2"), ("Anna", "wrong"), ("Anna", "' OR 'a' = 'a")]:
    row = sign_in(name, code)
    print(f"{name}, {code}:", f"welcome, {row[0]}" if row else "refused")
members.close()
