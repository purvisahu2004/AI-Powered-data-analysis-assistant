
# Database Table Relationships

## 1. Customers and Orders

Relationship: One-to-Many

Join:
customers.customer_id = orders.customer_id

Explanation:
One customer can place multiple orders.
Each order belongs to one customer.

## 2. Categories and Products

Relationship: One-to-Many

Join:
categories.category_id = products.category_id

Explanation:
One category can contain multiple products.
Each product belongs to one category.

## 3. Orders and Order Items

Relationship: One-to-Many

Join:
orders.order_id = order_items.order_id

Explanation:
One order can contain multiple order items.
Each order item belongs to one order.

## 4. Products and Order Items

Relationship: One-to-Many

Join:
products.product_id = order_items.product_id

Explanation:
One product can appear in multiple order items.
Each order item references one product.

## 5. Orders and Payments

Relationship: One-to-Many

Join:
orders.order_id = payments.order_id

Explanation:
One order can have multiple payment records.
Each payment record belongs to one order.

## Important Join Paths

To retrieve customer order information:
customers -> orders

To retrieve product category information:
products -> categories

To retrieve product sales:
orders -> order_items -> products

To retrieve category revenue:
orders -> order_items -> products -> categories

To retrieve customer revenue:
customers -> orders -> order_items

To retrieve payment information:
orders -> payments
