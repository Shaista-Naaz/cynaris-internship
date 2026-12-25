from pathlib import Path
import pandas as pd

base_dir = next(Path(".").glob("*resh*rocer*")) / "data"

p200_files = [
    "p200_cities.csv",
    "p200_skus.csv",
    "p200_orders.csv",
    "p200_cart_events.csv",
]

for fname in p200_files:
    df = pd.read_csv(base_dir / fname)
    print(f"\n=== {fname} ({len(df)} rows, {len(df.columns)} cols) ===")
    print("Columns:", list(df.columns))
    print("Missing values:\n", df.isnull().sum()[df.isnull().sum() > 0])
    print("Duplicate rows:", df.duplicated().sum())
    print(df.head(2))
