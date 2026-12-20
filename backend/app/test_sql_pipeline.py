
from app.sql.executor import execute_sql


test_queries = {

    "Valid query": """
        SELECT product_name, price
        FROM products
        LIMIT 5
    """,

    "Delete query": """
        DELETE FROM customers
    """,

    "Drop query": """
        DROP TABLE products
    """,

    "Invalid SQL": """
        SELECT * FORM customers
    """
}


for test_name, query in test_queries.items():

    print("\n" + "=" * 50)
    print("TEST:", test_name)

    result = execute_sql(query)

    print("RESULT:", result)
