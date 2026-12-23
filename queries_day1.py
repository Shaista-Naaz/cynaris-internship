import sqlite3
import pandas as pd


def run_day1_queries() -> None:
    """Create the sample sales database, run 10 SELECT queries, and export North sales."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE sales (
            id INTEGER PRIMARY KEY,
            product TEXT,
            region TEXT,
            amount DECIMAL(10,2),
            sale_date DATE,
            quantity INTEGER,
            discount DECIMAL(4,2)
        )
        """
    )

    sales_data = [
        (1, "Laptop", "North", 85000, "2026-01-15", 2, 0.05),
        (2, "Phone", "South", 45000, "2026-02-20", 5, 0.10),
        (3, "Tablet", "East", 32000, "2026-01-28", 3, 0.00),
        (4, "Laptop", "West", 85000, "2026-03-10", 1, 0.15),
        (5, "Phone", "North", 45000, "2026-02-05", 4, 0.05),
        (6, "Headphones", "South", 8000, "2026-03-15", 10, 0.00),
        (7, "Tablet", "North", 32000, "2026-04-01", 2, 0.08),
        (8, "Laptop", "East", 85000, "2026-01-20", 3, 0.10),
        (9, "Phone", "West", 45000, "2026-04-18", 6, 0.00),
        (10, "Headphones", "East", 8000, "2026-02-28", 8, 0.05),
        (11, "Tablet", "South", 32000, "2026-03-22", 1, 0.12),
        (12, "Laptop", "South", 85000, "2026-05-10", 2, None),
    ]
    cursor.executemany("INSERT INTO sales VALUES (?,?,?,?,?,?,?)", sales_data)
    conn.commit()

    # Query 1: Select specific columns
    q1 = pd.read_sql("SELECT id, product, region, amount FROM sales", conn)

    # Query 2: Filter North region (exported to CSV)
    q2_north = pd.read_sql(
        "SELECT id, product, region, amount, sale_date, quantity, discount "
        "FROM sales WHERE region = 'North'",
        conn,
    )

    # Query 3: AND condition
    q3 = pd.read_sql(
        "SELECT id, product, region, amount FROM sales "
        "WHERE region = 'North' AND amount > 40000",
        conn,
    )

    # Query 4: OR condition
    q4 = pd.read_sql(
        "SELECT id, product, region, amount FROM sales "
        "WHERE region = 'North' OR region = 'South'",
        conn,
    )

    # Query 5: NOT condition
    q5 = pd.read_sql(
        "SELECT id, product, region, amount FROM sales WHERE NOT region = 'East'",
        conn,
    )

    # Query 6: IN operator
    q6 = pd.read_sql(
        "SELECT id, product, region, amount FROM sales "
        "WHERE product IN ('Laptop', 'Tablet')",
        conn,
    )

    # Query 7: BETWEEN operator
    q7 = pd.read_sql(
        "SELECT id, product, region, amount FROM sales "
        "WHERE amount BETWEEN 30000 AND 50000",
        conn,
    )

    # Query 8: LIKE prefix
    q8 = pd.read_sql(
        "SELECT id, product, region, amount FROM sales WHERE product LIKE 'Lap%'",
        conn,
    )

    # Query 9: LIKE substring
    q9 = pd.read_sql(
        "SELECT id, product, region, amount FROM sales WHERE product LIKE '%Phone%'",
        conn,
    )

    # Query 10: IS NULL check
    q10 = pd.read_sql(
        "SELECT id, product, region, amount, discount FROM sales "
        "WHERE discount IS NULL",
        conn,
    )

    # Export North sales to CSV
    q2_north.to_csv("north_sales.csv", index=False)
    conn.close()


if __name__ == "__main__":
    run_day1_queries()
