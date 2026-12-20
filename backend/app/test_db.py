from sqlalchemy import text
from app.database.connection import engine

with engine.connect() as connection:

    database = connection.execute(
        text("SELECT DATABASE()")
    ).scalar()

    print("Connected database:", database)

    result = connection.execute(
        text("""
            SELECT
                product_id,
                product_name,
                stock_quantity
            FROM products
            ORDER BY stock_quantity ASC
        """)
    )

    rows = result.mappings().all()

    print("Total products:", len(rows))

    for row in rows:
        print(dict(row))