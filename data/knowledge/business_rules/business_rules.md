
# Business Rules

1. Only completed orders are included in completed-order revenue.

2. Pending, cancelled and shipped orders are excluded from completed-order revenue.

3. Completed-order revenue is calculated using:
   quantity * historical unit_price.

4. Current product price must not be used to calculate historical sales.

5. Successful payments are used when calculating collected revenue.

6. Failed, pending and refunded payments are excluded from collected revenue.

7. Products with no completed sales should not appear in top-selling product results unless the user explicitly requests all products.

8. A customer can place multiple orders.

9. An order can contain multiple products.

10. An order can have multiple payment records.

11. Never join order_items and payments directly for a revenue calculation without first aggregating appropriately. Multiple payment records and multiple order items can multiply rows and inflate totals.

12. All generated SQL must be validated before execution.

13. Only permitted read operations should be executed.
