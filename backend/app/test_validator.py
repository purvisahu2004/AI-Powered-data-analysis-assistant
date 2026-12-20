
from app.sql.validator import validate_sql


test_queries = [
    "SELECT * FROM customers",

    "SELECT COUNT(*) FROM orders",

    "DELETE FROM customers",

    "DROP TABLE products",

    "UPDATE products SET price = 100",

    "SELECT * FROM customers; DELETE FROM customers"
]


for query in test_queries:

    result = validate_sql(query)

    print("\nQuery:", query)
    print("Result:", result)
