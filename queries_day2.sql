-- Week 1 Day 2: SQL Joins — Combining Tables
-- Demonstrates INNER JOIN, LEFT JOIN, RIGHT JOIN, FULL OUTER JOIN, Self-Join, and Duplicate Fix

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(50),
    city VARCHAR(30)
);

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    product VARCHAR(50),
    amount DECIMAL(10, 2)
);

INSERT INTO customers (customer_id, customer_name, city) VALUES
    (1, 'Aarav Sharma', 'Mumbai'),
    (2, 'Priya Nair', 'Bengaluru'),
    (3, 'Rohan Verma', 'Mumbai'),
    (4, 'Ananya Iyer', 'Delhi');

INSERT INTO orders (order_id, customer_id, product, amount) VALUES
    (101, 1, 'Fresh Apples', 450.00),
    (102, 1, 'Organic Milk', 120.00),
    (103, 2, 'Brown Bread', 85.00),
    (104, 5, 'Olive Oil', 890.00);

-- 1. INNER JOIN: Only customers who have placed orders
SELECT
    c.customer_id,
    c.customer_name,
    c.city,
    o.order_id,
    o.product,
    o.amount
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

-- 2. LEFT JOIN: All customers, including those with zero orders
SELECT
    c.customer_id,
    c.customer_name,
    c.city,
    o.order_id,
    o.amount
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id;

-- 3. RIGHT JOIN: All orders, including orders without a matching customer record
SELECT
    c.customer_id,
    c.customer_name,
    o.order_id,
    o.product,
    o.amount
FROM customers c
RIGHT JOIN orders o
    ON c.customer_id = o.customer_id;

-- 4. FULL OUTER JOIN: All customers and all orders combined
SELECT
    c.customer_id,
    c.customer_name,
    o.order_id,
    o.product,
    o.amount
FROM customers c
FULL OUTER JOIN orders o
    ON c.customer_id = o.customer_id;

-- 5. Self-Join: Find pairs of customers living in the same city
SELECT
    c1.customer_name AS customer_1,
    c2.customer_name AS customer_2,
    c1.city
FROM customers c1
INNER JOIN customers c2
    ON c1.city = c2.city
    AND c1.customer_id < c2.customer_id;

-- 6. Stretch Goal: Preventing duplicate customer rows by pre-aggregating orders before JOIN
SELECT
    c.customer_id,
    c.customer_name,
    c.city,
    COALESCE(o_summary.total_orders, 0) AS total_orders,
    COALESCE(o_summary.total_spent, 0.00) AS total_spent
FROM customers c
LEFT JOIN (
    SELECT
        customer_id,
        COUNT(order_id) AS total_orders,
        SUM(amount) AS total_spent
    FROM orders
    GROUP BY customer_id
) o_summary
    ON c.customer_id = o_summary.customer_id;
