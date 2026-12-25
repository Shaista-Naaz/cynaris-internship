-- Week 1 Day 3: SQL Aggregations — GROUP BY, HAVING & Window Functions
-- Demonstrates COUNT, SUM, AVG, MIN, MAX, GROUP BY (region, category, month), HAVING, and SUM() OVER()

CREATE TABLE retail_sales (
    sale_id INT PRIMARY KEY,
    sale_date DATE,
    region VARCHAR(20),
    category VARCHAR(30),
    units INT,
    amount DECIMAL(10, 2)
);

INSERT INTO retail_sales (sale_id, sale_date, region, category, units, amount) VALUES
    (1, '2026-01-05', 'North', 'Electronics', 2, 50000.00),
    (2, '2026-01-14', 'South', 'Groceries', 10, 4500.00),
    (3, '2026-01-22', 'North', 'Groceries', 8, 3600.00),
    (4, '2026-02-03', 'West', 'Electronics', 1, 28000.00),
    (5, '2026-02-11', 'South', 'Clothing', 4, 6000.00),
    (6, '2026-02-19', 'East', 'Groceries', 12, 5400.00),
    (7, '2026-03-02', 'North', 'Electronics', 3, 75000.00),
    (8, '2026-03-15', 'West', 'Clothing', 5, 7500.00),
    (9, '2026-03-25', 'South', 'Electronics', 2, 46000.00);

-- Query 1: Overall KPI summary using COUNT, SUM, AVG, MIN, MAX
SELECT
    COUNT(*) AS total_orders,
    SUM(amount) AS total_revenue,
    ROUND(AVG(amount), 2) AS avg_order_value,
    MIN(amount) AS smallest_order,
    MAX(amount) AS largest_order
FROM retail_sales;

-- Query 2: Total revenue and units sold grouped by region
SELECT
    region,
    COUNT(sale_id) AS order_count,
    SUM(units) AS total_units,
    SUM(amount) AS regional_revenue
FROM retail_sales
GROUP BY region
ORDER BY regional_revenue DESC;

-- Query 3: Average, minimum, and maximum order value grouped by category
SELECT
    category,
    COUNT(*) AS order_count,
    ROUND(AVG(amount), 2) AS avg_revenue,
    MIN(amount) AS min_revenue,
    MAX(amount) AS max_revenue
FROM retail_sales
GROUP BY category;

-- Query 4: Monthly revenue trend grouped by month (YYYY-MM)
SELECT
    SUBSTR(CAST(sale_date AS VARCHAR(10)), 1, 7) AS sale_month,
    COUNT(*) AS monthly_orders,
    SUM(amount) AS monthly_revenue
FROM retail_sales
GROUP BY SUBSTR(CAST(sale_date AS VARCHAR(10)), 1, 7)
ORDER BY sale_month;

-- Query 5: Multi-column GROUP BY (region + category)
SELECT
    region,
    category,
    SUM(units) AS total_units,
    SUM(amount) AS total_revenue
FROM retail_sales
GROUP BY region, category
ORDER BY region, total_revenue DESC;

-- Query 6: HAVING clause — regions with total revenue above 50,000
SELECT
    region,
    COUNT(*) AS total_orders,
    SUM(amount) AS regional_revenue
FROM retail_sales
GROUP BY region
HAVING SUM(amount) > 50000;

-- Query 7: HAVING with multiple conditions — categories with at least 2 orders and AVG > 10,000
SELECT
    category,
    COUNT(*) AS order_count,
    ROUND(AVG(amount), 2) AS avg_revenue
FROM retail_sales
GROUP BY category
HAVING COUNT(*) >= 2 AND AVG(amount) > 10000;

-- Query 8: Combining WHERE (row filter before grouping) + GROUP BY + HAVING (group filter after grouping)
SELECT
    region,
    category,
    SUM(amount) AS filtered_revenue
FROM retail_sales
WHERE units >= 2
GROUP BY region, category
HAVING SUM(amount) > 10000;

-- Query 9 (Window Function & Stretch Goal): Running total & regional share using SUM() OVER() without collapsing rows
SELECT
    sale_id,
    sale_date,
    region,
    category,
    amount,
    SUM(amount) OVER (ORDER BY sale_date, sale_id) AS running_total_revenue,
    SUM(amount) OVER (PARTITION BY region) AS region_total_revenue
FROM retail_sales
ORDER BY sale_date, sale_id;
