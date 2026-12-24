from pathlib import Path
import pandas as pd

base_dir = next(Path(".").glob("*resh*rocer*")) / "data"
clean_dir = base_dir / "cleaned"
clean_dir.mkdir(exist_ok=True)

sales = pd.read_csv(base_dir / "da_sales_transactions.csv")
products = pd.read_csv(base_dir / "da_product_catalogue.csv")
customers = pd.read_csv(base_dir / "da_customer_profiles.csv")

# 1. Fix date data types (from str to datetime)
sales["Date"] = pd.to_datetime(sales["Date"])
customers["First_Purchase_Date"] = pd.to_datetime(customers["First_Purchase_Date"])
customers["Last_Purchase_Date"] = pd.to_datetime(customers["Last_Purchase_Date"])

# 2. Trim whitespace on text columns & remove any exact duplicates
for df in (sales, products, customers):
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()
    df.drop_duplicates(inplace=True)

# 3. Add calculated Net_Revenue column on sales for Week 2 analysis
sales["Net_Revenue"] = (sales["Units"] * sales["Unit_Price"] * (1 - sales["Discount_Pct"] / 100)).round(2)

sales.to_csv(clean_dir / "da_sales_transactions_clean.csv", index=False)
products.to_csv(clean_dir / "da_product_catalogue_clean.csv", index=False)
customers.to_csv(clean_dir / "da_customer_profiles_clean.csv", index=False)

print("Cleaned files saved to:", clean_dir)
print("Sales Date dtype after cleaning:", sales["Date"].dtype)
print("Customer First_Purchase_Date dtype:", customers["First_Purchase_Date"].dtype)
print("Customer Last_Purchase_Date dtype:", customers["Last_Purchase_Date"].dtype)
