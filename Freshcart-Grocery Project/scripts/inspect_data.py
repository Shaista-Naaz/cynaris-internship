from pathlib import Path
import pandas as pd

# Automatically finds your FreshCart folder regardless of capital letters or spaces
base_dir = next(Path(".").glob("*resh*rocer*")) / "data"

files = {
    "sales": base_dir / "da_sales_transactions.csv",
    "products": base_dir / "da_product_catalogue.csv",
    "customers": base_dir / "da_customer_profiles.csv",
}

for name, path in files.items():
    df = pd.read_csv(path)
    print(f"\n=== {name.upper()} ({len(df)} rows, {len(df.columns)} cols) ===")
    print("Columns:", list(df.columns))
    print("Missing values:\n", df.isnull().sum()[df.isnull().sum() > 0])
    print("Duplicate rows:", df.duplicated().sum())
    print(df.head(2))
