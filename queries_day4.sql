-- Week 1 Day 4: SQL Subqueries & CTEs
-- Demonstrates Non-Correlated Subquery, Correlated Subquery, CTE (WITH), Chained CTEs, and EXISTS vs IN

CREATE TABLE sales_team (
    rep_id INT PRIMARY KEY,
    rep_name VARCHAR(50),
    region VARCHAR(20),
    sales_amount DECIMAL(10, 2)
);

INSERT INTO sales_team (rep_id, rep_name, region, sales_amount) VALUES
    (1, 'Aarav', 'North', 85000.00),
    (2, 'Diya', 'North', 62000.00),
    (3, 'Rohan', 'South', 94000.00),
    (4, 'Meera', 'South', 71000.00),
    (5, 'Kabir', 'West', 55000.00),
    (6, 'Ananya', 'West', 88000.00),
    (7, 'Vikram', 'East', 49000.00),
    (8, 'Sneha', 'East', 67000.00);

-- 1. Non-Correlated Subquery: Find reps with above-average sales across the company
SELECT
    rep_id,
    rep_name,
    region,
    sales_amount
FROM sales_team
WHERE sales_amount > (
    SELECT AVG(sales_amount)
    FROM sales_team
)
ORDER BY sales_amount DESC;

-- 2. Correlated Subquery: Find the top performer in each region
SELECT
    s1.region,
    s1.rep_name,
    s1.sales_amount
FROM sales_team s1
WHERE s1.sales_amount = (
    SELECT MAX(s2.sales_amount)
    FROM sales_team s2
    WHERE s2.region = s1.region
)
ORDER BY s1.sales_amount DESC;

-- 3. CTE (WITH clause): Rewrite above-average sales cleanly using a named temporary result
WITH company_avg AS (
    SELECT AVG(sales_amount) AS avg_sales
    FROM sales_team
)
SELECT
    s.rep_id,
    s.rep_name,
    s.region,
    s.sales_amount,
    ROUND(c.avg_sales, 2) AS company_avg_sales
FROM sales_team s
CROSS JOIN company_avg c
WHERE s.sales_amount > c.avg_sales
ORDER BY s.sales_amount DESC;

-- 4. Chaining 2 CTEs in a single query
WITH regional_summary AS (
    SELECT
        region,
        COUNT(rep_id) AS rep_count,
        SUM(sales_amount) AS total_region_sales,
        ROUND(AVG(sales_amount), 2) AS avg_region_sales
    FROM sales_team
    GROUP BY region
),
top_regions AS (
    SELECT
        region,
        rep_count,
        total_region_sales,
        avg_region_sales
    FROM regional_summary
    WHERE total_region_sales > 130000
)
SELECT
    region,
    rep_count,
    total_region_sales,
    avg_region_sales
FROM top_regions
ORDER BY total_region_sales DESC;

-- 5. EXISTS vs IN: Find reps in regions that have at least one rep over 90,000
SELECT
    s1.rep_name,
    s1.region,
    s1.sales_amount
FROM sales_team s1
WHERE EXISTS (
    SELECT 1
    FROM sales_team s2
    WHERE s2.region = s1.region
      AND s2.sales_amount > 90000
);
