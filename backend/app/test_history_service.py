
from app.services.history_service import save_query_history


result = save_query_history(
    user_question="What are the top 5 selling products?",
    generated_sql="""
        SELECT product_name
        FROM products
        LIMIT 5;
    """,
    answer="Here are the top 5 products.",
    status="success"
)

print(result)
