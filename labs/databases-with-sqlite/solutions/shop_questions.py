"""Asks the shop four questions."""

from contextlib import closing

from shop import open_shop

QUESTIONS = {
    "What has each customer spent?": """
        SELECT customers.name, COALESCE(SUM(sales.amount * products.cents), 0)
        FROM customers
        LEFT JOIN sales ON sales.customer = customers.code
        LEFT JOIN products ON products.code = sales.product
        GROUP BY customers.code
        ORDER BY customers.code""",
    "Which product was never sold?": """
        SELECT products.name
        FROM products
        LEFT JOIN sales ON sales.product = products.code
        WHERE sales.number IS NULL""",
    "What came in each month?": """
        SELECT SUBSTR(sales.day, 1, 7) AS month, SUM(sales.amount * products.cents)
        FROM sales
        JOIN products ON products.code = sales.product
        GROUP BY month
        ORDER BY month""",
    "Who bought honey?": """
        SELECT customers.name
        FROM sales
        JOIN customers ON customers.code = sales.customer
        JOIN products ON products.code = sales.product
        WHERE products.name = 'honey'
        ORDER BY customers.name""",
}

with closing(open_shop()) as db:
    for question, query in QUESTIONS.items():
        print(question)
        for row in db.execute(query):
            print("   ", *row)
