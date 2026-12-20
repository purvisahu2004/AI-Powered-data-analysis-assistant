
# from app.sql.executor import execute_sql

# query = """
# SELECT
#     p.product_name,
#     SUM(oi.quantity) AS total_quantity_sold
# FROM order_items oi
# JOIN products p
#     ON oi.product_id = p.product_id
# JOIN orders o
#     ON oi.order_id = o.order_id
# WHERE o.status = 'Completed'
# GROUP BY p.product_id, p.product_name
# ORDER BY total_quantity_sold DESC
# LIMIT 5;
# """

# result = execute_sql(query)

# print(result)


from sqlalchemy import text
from app.database.connection import engine

query = """
SELECT product_id, product_name, stock_quantity
FROM products
WHERE stock_quantity < 10
"""

with engine.connect() as connection:

    print("\nDATABASE:")
    print(connection.execute(
        text("SELECT DATABASE()")
    ).scalar())

    print("\nALL PRODUCTS:")
    all_products = connection.execute(
        text("""
            SELECT product_id, product_name, stock_quantity
            FROM products
            ORDER BY stock_quantity ASC
        """)
    ).mappings().all()

    for product in all_products:
        print(dict(product))

    print("\nPRODUCTS WITH STOCK BELOW 10:")
    filtered_products = connection.execute(
        text(query)
    ).mappings().all()

    for product in filtered_products:
        print(dict(product))

    print("\nFILTERED ROW COUNT:", len(filtered_products))
