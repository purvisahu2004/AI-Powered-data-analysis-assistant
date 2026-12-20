
# Business Analytics Database Schema

Database Name: business_analytics
Database Type: MySQL 8

## 1. Customers Table

Table: customers

Description:
Stores information about registered customers.

Columns:
- customer_id: INT, Primary Key, Auto Increment
- customer_name: VARCHAR(100), Customer's name
- email: VARCHAR(150), Unique customer email
- city: VARCHAR(100), Customer's city
- country: VARCHAR(100), Customer's country
- registration_date: DATE, Customer registration date

## 2. Categories Table

Table: categories

Description:
Stores product categories.

Columns:
- category_id: INT, Primary Key, Auto Increment
- category_name: VARCHAR(100), Unique category name
- description: TEXT, Category description

## 3. Products Table

Table: products

Description:
Stores products available for purchase.

Columns:
- product_id: INT, Primary Key, Auto Increment
- product_name: VARCHAR(150), Product name
- category_id: INT, Foreign Key referencing categories.category_id
- price: DECIMAL(10,2), Current product price
- stock_quantity: INT, Available inventory

Important:
The products.price column represents the current product price.
Use order_items.unit_price for historical sales calculations.

## 4. Orders Table

Table: orders

Description:
Stores customer orders.

Columns:
- order_id: INT, Primary Key, Auto Increment
- customer_id: INT, Foreign Key referencing customers.customer_id
- order_date: DATE, Order placement date
- status: VARCHAR(30), Order status

Allowed order statuses:
- Pending
- Completed
- Cancelled
- Shipped

## 5. Order Items Table

Table: order_items

Description:
Stores individual products included in each order.

Columns:
- item_id: INT, Primary Key, Auto Increment
- order_id: INT, Foreign Key referencing orders.order_id
- product_id: INT, Foreign Key referencing products.product_id
- quantity: INT, Number of units purchased
- unit_price: DECIMAL(10,2), Historical price per unit

Important:
This table connects orders and products.
An order can contain multiple products.
A product can appear in multiple orders.

## 6. Payments Table

Table: payments

Description:
Stores payment transactions associated with orders.

Columns:
- payment_id: INT, Primary Key, Auto Increment
- order_id: INT, Foreign Key referencing orders.order_id
- payment_date: DATE, Payment transaction date
- amount: DECIMAL(10,2), Payment amount
- payment_method: VARCHAR(50), Payment method
- payment_status: VARCHAR(30), Payment status

Allowed payment statuses:
- Successful
- Failed
- Refunded
- Pending

Important:
An order can have multiple payment records.
