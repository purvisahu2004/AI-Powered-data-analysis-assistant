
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
    },
    
    {
        "id": 5,
        "question": "Which customers have never placed an order?",
        "reference_sql": """
            SELECT
                c.customer_id,
                c.customer_name
            FROM customers c
            WHERE NOT EXISTS (
                SELECT 1
                FROM orders o
                WHERE o.customer_id = c.customer_id
            )
        """
    },

    {
        "id": 6,
        "question": "What is the average price of all products?",
        "reference_sql": """
            SELECT
                AVG(price) AS average_price
            FROM products
        """
    },

    {
        "id": 7,
        "question": "Which cities have more than one registered customer?",
        "reference_sql": """
            SELECT
                city,
                COUNT(*) AS total_customers
            FROM customers
            GROUP BY city
            HAVING COUNT(*) > 1
        """
    },

    {
        "id": 8,
        "question": "Show each customer's total number of orders.",
         "reference_sql": """
         SELECT
        c.customer_id,
        c.customer_name,
        COUNT(o.order_id) AS total_orders
        FROM customers c
        LEFT JOIN orders o
        ON c.customer_id = o.customer_id
        GROUP BY c.customer_id, c.customer_name
        """
    },

    {
        "id": 9,
        "question": "Which products have never been ordered?",
        "reference_sql": """
            SELECT
                p.product_id,
                p.product_name
            FROM products p
            WHERE NOT EXISTS (
                SELECT 1
                FROM order_items oi
                WHERE oi.product_id = p.product_id
            )
        """
    },

    {
        "id": 10,
        "question": "What percentage of orders are cancelled?",
        "reference_sql": """
            SELECT
                ROUND(
                    SUM(CASE
                        WHEN status = 'Cancelled' THEN 1
                        ELSE 0
                    END) * 100.0 / NULLIF(COUNT(*), 0),
                    2
                ) AS cancelled_percentage
            FROM orders
        """
    }

   


]
