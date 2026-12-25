from pathlib import Path
import pandas as pd

base_dir = next(Path(".").glob("*resh*rocer*")) / "data"
clean_dir = base_dir / "cleaned"
clean_dir.mkdir(exist_ok=True)

cities = pd.read_csv(base_dir / "p200_cities.csv")
skus = pd.read_csv(base_dir / "p200_skus.csv")
orders = pd.read_csv(base_dir / "p200_orders.csv")
events = pd.read_csv(base_dir / "p200_cart_events.csv")

# 1. Convert date columns from text to datetime
orders["order_date"] = pd.to_datetime(orders["order_date"])
events["event_date"] = pd.to_datetime(events["event_date"])

# 2. Impute expected nulls in abandon_reason where purchased == 1
events["abandon_reason"] = events["abandon_reason"].fillna("Purchased")

# 3. Trim extra spaces on text columns & verify no duplicates
for df in (cities, skus, orders, events):
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()
    df.drop_duplicates(inplace=True)

# 4. Add helpful Week 2 columns on orders (delivery delay & late flag)
orders["delivery_delay_min"] = orders["delivery_minutes"] - orders["promised_minutes"]
orders["is_late"] = (orders["delivery_minutes"] > orders["promised_minutes"]).astype(int)

cities.to_csv(clean_dir / "p200_cities_clean.csv", index=False)
skus.to_csv(clean_dir / "p200_skus_clean.csv", index=False)
orders.to_csv(clean_dir / "p200_orders_clean.csv", index=False)
events.to_csv(clean_dir / "p200_cart_events_clean.csv", index=False)

print("Cleaned p200 files saved to:", clean_dir)
print("Remaining nulls in events:", events.isnull().sum().sum())
print("Late deliveries (>45 min):", orders["is_late"].sum(), "out of", len(orders))
