# FreshCart Grocery - Week 1 Data Quality Report

## 1. Dataset Overview & Data Types

I checked all three CSV files in the FreshCart Grocery data pack:

- `da_sales_transactions.csv`: 1,000 rows and 11 columns (`Transaction_ID`, `Date`, `Customer_ID`, `Product_ID`, `Category`, `Units`, `Unit_Price`, `Discount_Pct`, `Channel`, `City`, `Return_Flag`).
- `da_product_catalogue.csv`: 50 rows and 7 columns (`Product_ID`, `Name`, `Category`, `MRP`, `COGS`, `Stock_Units`, `Avg_Monthly_Sales`).
- `da_customer_profiles.csv`: 200 rows and 10 columns (`Customer_ID`, `City`, `Age_Band`, `Gender`, `Acquisition_Channel`, `First_Purchase_Date`, `Total_Orders`, `Total_Revenue`, `Last_Purchase_Date`, `Churned`).

## 2. Null Rates, Duplicates & Outlier Findings

- **Missing Values (Nulls):** All 3 files have **0% missing values** (`0` blank cells across every column), so no imputation was needed.
- **Duplicate Rows:** Found **0 exact duplicate rows** in all three files.
- **Outliers & Range Check:**
  - In `da_sales_transactions.csv`, `Units` ranges from 1 to 5 (mean 3.10), `Unit_Price` from 506 to 4,996 (mean 2,745.83), `Discount_Pct` from 0% to 15%, and `Return_Flag` is valid binary (`0` or `1`, ~10% return rate). No extreme or negative outliers were found.
  - In `da_product_catalogue.csv`, `MRP` ranges from 133 to 4,992 and `COGS` from 45 to 2,329, with all `Stock_Units` positive (8 to 498).
  - In `da_customer_profiles.csv`, `Total_Orders` ranges from 1 to 20, `Total_Revenue` from 573 to 49,920, and `Churned` is valid binary (`0` or `1`, 3% churn rate).
- **Data Type Issue Found:** In the raw CSVs, `Date` (sales) and `First_Purchase_Date` / `Last_Purchase_Date` (customers) were stored as plain text strings (`str`) instead of `datetime` values.

## 3. Cleaning Actions & Before/After Summary

| Check / Metric                                                          | Before Cleaning        | After Cleaning (`data/cleaned/`)                                                          |
| :---------------------------------------------------------------------- | :--------------------- | :---------------------------------------------------------------------------------------- |
| Total Rows (`Sales` / `Products` / `Customers`)                         | 1,000 / 50 / 200       | 1,000 / 50 / 200 (all valid rows retained)                                                |
| Null Values Across All Tables                                           | 0 nulls (0.0%)         | 0 nulls (0.0%)                                                                            |
| Duplicate Rows                                                          | 0 duplicates           | 0 duplicates verified                                                                     |
| Date Column Types (`Date`, `First_Purchase_Date`, `Last_Purchase_Date`) | Stored as text (`str`) | Converted to `datetime64` format                                                          |
| Text Whitespace                                                         | Untrimmed strings      | Trimmed leading/trailing spaces                                                           |
| Derived Columns Added                                                   | None                   | Added `Net_Revenue` (`Units * Unit_Price * (1 - Discount_Pct/100)`) in cleaned sales file |
