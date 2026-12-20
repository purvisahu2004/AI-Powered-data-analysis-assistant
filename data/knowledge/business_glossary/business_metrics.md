
# Business Metrics Glossary

## 1. Total Customers

Definition:
Total number of registered customers.

SQL logic:
COUNT(*) FROM customers

## 2. Total Orders

Definition:
Total number of records in the orders table.

SQL logic:
COUNT(*) FROM orders

## 3. Completed Orders

Definition:
Orders whose status is Completed.

Filter:
orders.status = 'Completed'

## 4. Total Quantity Sold

Definition:
Total number of product units sold through completed orders.

SQL logic:
SUM(order_items.quantity)

Required filter:
orders.status = 'Completed'

## 5. Completed-Order Revenue

Definition:
Gross sales value of completed orders.

Formula:
SUM(order_items.quantity * order_items.unit_price)

Required filter:
orders.status = 'Completed'

Important:
Use order_items.unit_price, not products.price.

## 6. Collected Revenue

Definition:
Total amount from successful payment transactions.

SQL logic:
SUM(payments.amount)

Required filter:
payments.payment_status = 'Successful'

Important:
This is a payment-based metric, not the same as completed-order revenue.

## 7. Top-Selling Product

Definition:
A product ranked by total quantity sold.

Ranking:
SUM(order_items.quantity) DESC

Include only completed orders.

## 8. Highest Revenue Product

Definition:
A product ranked by completed-order sales value.

Formula:
SUM(order_items.quantity * order_items.unit_price)

Include only completed orders.

## 9. Average Order Value

Definition:
Average completed-order sales value.

Formula:
Total completed-order revenue / Number of completed orders

Important:
Count distinct completed order IDs, not order item rows.
