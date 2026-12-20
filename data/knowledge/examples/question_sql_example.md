
# Natural Language to SQL Examples

Database: business_analytics
SQL Dialect: MySQL 8

## Example 1: Total number of customers

Question:
How many customers are registered?

SQL:
SELECT COUNT(*) AS total_customers
FROM customers;

Relevant Tables:
customers

## Example 2: Count orders by status

Question:
How many orders are completed, pending, cancelled and shipped?

SQL:
SELECT
    status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY status;

Relevant Tables:
orders

## Example 3: Top-selling products

Question:
Which are the top five selling products?

SQL:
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
LIMIT 5;

Relevant Tables:
products, order_items, orders

## Example 4: Completed-order revenue

Question:
What is the total revenue from completed orders?

SQL:
SELECT
    SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.status = 'Completed';

Relevant Tables:
order_items, orders

## Example 5: Revenue by category

Question:
Which product category generates the highest revenue?

SQL:
SELECT
    c.category_name,
    SUM(oi.quantity * oi.unit_price) AS category_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
JOIN categories c
    ON p.category_id = c.category_id
JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.status = 'Completed'
GROUP BY c.category_id, c.category_name
ORDER BY category_revenue DESC;

Relevant Tables:
categories, products, order_items, orders

## Example 6: Customers by city

Question:
How many customers are there in each city?

SQL:
SELECT
    city,
    COUNT(*) AS total_customers
FROM customers
GROUP BY city
ORDER BY total_customers DESC;

Relevant Tables:
customers

## Example 7: Average order value

Question:
What is the average value of a completed order?

SQL:
SELECT
    SUM(order_revenue) / COUNT(*) AS average_order_value
FROM (
    SELECT
        o.order_id,
        SUM(oi.quantity * oi.unit_price) AS order_revenue
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    WHERE o.status = 'Completed'
    GROUP BY o.order_id
) AS completed_orders;

Relevant Tables:
orders, order_items

## Example 8: Highest revenue product

Question:
Which product generated the highest revenue?

SQL:
SELECT
    p.product_name,
    SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.status = 'Completed'
GROUP BY p.product_id, p.product_name
ORDER BY total_revenue DESC
LIMIT 1;

Relevant Tables:
products, order_items, orders

## Example 9: Customers and their orders

Question:
Show customer names and their total number of orders.

SQL:
SELECT
    c.customer_name,
    COUNT(o.order_id) AS total_orders
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_orders DESC;

Relevant Tables:
customers, orders

## Example 10: Successful collected payments

Question:
How much money has been collected through successful payments?

SQL:
SELECT
    SUM(amount) AS collected_revenue
FROM payments
WHERE payment_status = 'Successful';

Relevant Tables:
payments
