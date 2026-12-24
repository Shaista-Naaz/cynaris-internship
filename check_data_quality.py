from pathlib import Path
import pandas as pd

base_dir = next(Path(".").glob("*resh*rocer*")) / "data"

files = {
    "da_sales_transactions.csv": pd.read_csv(base_dir / "da_sales_transactions.csv"),
    "da_product_catalogue.csv": pd.read_csv(base_dir / "da_product_catalogue.csv"),
    "da_customer_profiles.csv": pd.read_csv(base_dir / "da_customer_profiles.csv"),
}

for fname, df in files.items():
    print(f"\n==================== {fname} ====================")
    print("Rows:", len(df), "| Columns:", len(df.columns))
    print("\nData Types & Null %:")
    summary = pd.DataFrame({
        "dtype": df.dtypes,
        "null_count": df.isnull().sum(),
        "null_pct": (df.isnull().mean() * 100).round(2),
    })
    print(summary)
    print("\nExact Duplicate Rows:", df.duplicated().sum())
    print("\nNumeric Summary (for Outliers):")
    print(df.describe().round(2))
