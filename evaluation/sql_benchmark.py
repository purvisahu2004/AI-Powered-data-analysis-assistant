
SQL_BENCHMARK = [

    {
        "id": 1,
        "question": "What are the top 5 selling products?",

        "reference_sql": """
            SELECT
                p.product_name,
                SUM(oi.quantity) AS total_quantity_sold
            FROM order_items oi
            JOIN products p
                ON oi.product_id = p.product_id
            JOIN orders o
                ON oi.order_id = o.order_id
            WHERE o.status = 'Completed'
            GROUP BY p.product_id, p.product_name
            ORDER BY total_quantity_sold DESC
            LIMIT 5
        """
    },

    {
        "id": 2,
        "question": "Calculate the total revenue from completed orders.",

        "reference_sql": """
            SELECT
                SUM(oi.quantity * oi.unit_price) AS total_revenue
            FROM order_items oi
            JOIN orders o
                ON oi.order_id = o.order_id
            WHERE o.status = 'Completed'
        """
    },

    {
        "id": 3,
        "question": "How many customers are there in each city?",

        "reference_sql": """
            SELECT
                city,
                COUNT(*) AS total_customers
            FROM customers
            GROUP BY city
            ORDER BY total_customers DESC
        """
    },

    {
        "id": 4,
        "question": "Which payment methods are used by customers?",

        "reference_sql": """
            SELECT DISTINCT
                payment_method
            FROM payments
        """
    }

]
