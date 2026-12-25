from pathlib import Path
import pandas as pd

base_dir = next(Path(".").glob("*resh*rocer*")) / "data"

print("=== DATA DICTIONARY ===")
print((base_dir / "p200_data_dictionary.md").read_text(encoding="utf-8"))

files = {
    "p200_cities.csv": pd.read_csv(base_dir / "p200_cities.csv"),
    "p200_skus.csv": pd.read_csv(base_dir / "p200_skus.csv"),
    "p200_orders.csv": pd.read_csv(base_dir / "p200_orders.csv"),
    "p200_cart_events.csv": pd.read_csv(base_dir / "p200_cart_events.csv"),
}

for fname, df in files.items():
    print(f"\n==================== {fname} ====================")
    print("Rows:", len(df), "| Columns:", len(df.columns))
    print(pd.DataFrame({
        "dtype": df.dtypes,
        "null_count": df.isnull().sum(),
        "null_pct": (df.isnull().mean() * 100).round(2),
    }))
    print("Duplicates:", df.duplicated().sum())
    num_cols = df.select_dtypes(include="number")
    if not num_cols.empty:
        print("\nNumeric Summary:")
        print(num_cols.describe().round(2))

events = files["p200_cart_events.csv"]
print("\nAbandon reason nulls by purchased flag:")
print(events.groupby("purchased")["abandon_reason"].apply(lambda s: s.isnull().sum()))
print("\nCities in p200_cities:", files["p200_cities.csv"]["city"].tolist())
print("Cities in p200_orders:", files["p200_orders.csv"]["city"].unique().tolist())
