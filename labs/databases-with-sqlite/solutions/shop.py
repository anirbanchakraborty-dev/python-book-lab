"""A small shop for the exercises. Prices are whole cents."""

import sqlite3

SHOP = """
CREATE TABLE customers (code TEXT NOT NULL PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE products (
    code TEXT NOT NULL PRIMARY KEY,
    name TEXT NOT NULL,
    cents INTEGER NOT NULL CHECK (cents > 0),
    stock INTEGER NOT NULL CHECK (stock >= 0));
CREATE TABLE sales (
    number INTEGER PRIMARY KEY,
    customer TEXT NOT NULL REFERENCES customers (code),
    product TEXT NOT NULL REFERENCES products (code),
    amount INTEGER NOT NULL CHECK (amount > 0),
    day TEXT NOT NULL);
INSERT INTO customers VALUES ('C1', 'Anna'), ('C2', 'Omar'), ('C3', 'Sara');
INSERT INTO products VALUES
    ('P1', 'tea', 450, 12), ('P2', 'honey', 780, 3),
    ('P3', 'jam', 390, 8), ('P4', 'salt', 120, 20);
INSERT INTO sales (customer, product, amount, day) VALUES
    ('C1', 'P1', 2, '2027-02-26'), ('C2', 'P2', 1, '2027-02-27'),
    ('C1', 'P3', 1, '2027-03-02'), ('C2', 'P1', 1, '2027-03-02'),
    ('C1', 'P2', 1, '2027-03-05');
"""


def open_shop():
    """Return a new shop that is kept in memory only."""
    db = sqlite3.connect(":memory:")
    db.executescript(SHOP)
    db.execute("PRAGMA foreign_keys = ON")
    return db
