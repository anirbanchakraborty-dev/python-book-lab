"""Sells several products at once. All of them are in stock, or none is sold."""

import sqlite3
from contextlib import closing

from shop import open_shop


def sell(db, customer, basket, day):
    """Take the products from the stock and write the sales down."""
    with db:
        for product, amount in basket.items():
            db.execute(
                "UPDATE products SET stock = stock - ? WHERE code = ?",
                (amount, product),
            )
            db.execute(
                """INSERT INTO sales (customer, product, amount, day)
                   VALUES (?, ?, ?, ?)""",
                (customer, product, amount, day),
            )


def show_stock(db):
    rows = db.execute("SELECT name, stock FROM products ORDER BY code")
    print("   ", ", ".join(f"{name} {stock}" for name, stock in rows))


with closing(open_shop()) as db:
    show_stock(db)
    for basket in [{"P1": 2, "P2": 1}, {"P1": 1, "P2": 5}, {"P1": 1, "P9": 1}]:
        try:
            sell(db, "C3", basket, "2027-03-08")
            print(basket, "sold")
        except sqlite3.IntegrityError as error:
            print(basket, "refused:", error)
        show_stock(db)
    print("sales:", db.execute("SELECT COUNT(*) FROM sales").fetchone()[0])
