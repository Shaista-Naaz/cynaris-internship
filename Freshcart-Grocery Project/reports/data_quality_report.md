# FreshCart Grocery - Week 1 Data Quality Report

## 1. What I Checked (Data Types, Blank Cells, and Outliers)

- `p200_cities.csv` (4 rows, 1 column): Has `city` as text (`Bengaluru`, `Pune`, `Hyderabad`, `Chennai`), 0 blank cells, and 0 duplicate rows.
- `p200_skus.csv` (120 rows, 4 columns): Has `sku_id`, `sku_name`, `category`, and `price_inr` (Rs. 20 to Rs. 444, average Rs. 227.26), with 0 blank cells and 0 duplicate rows.
- `p200_orders.csv` (14,000 rows, 9 columns): Has 0 blank cells and 0 duplicate rows.
  - Data type issue: `order_date` was saved as plain text instead of a date.
  - Outlier check: `promised_minutes` is always 45 mins, while `delivery_minutes` goes from 12 mins up to 240 mins (75% of orders finish within 52 mins, so anything far above 45 mins is a late delivery outlier). Order values go from Rs. 66 to Rs. 4,111.
- `p200_cart_events.csv` (30,000 rows, 7 columns): Has 0 duplicate rows.
  - Data type issue: `event_date` was saved as plain text instead of a date.
  - Blank cells: `abandon_reason` had 21,408 blank cells (71.36%). When I grouped by `purchased`, all 21,408 blanks were on rows where `purchased = 1` (completed orders), and 0 blanks were on abandoned carts (`purchased = 0`).

## 2. Cleaning Steps & Before/After Summary

- **Rows & Duplicates:** Kept all valid rows across all 4 files (4 cities, 120 SKUs, 14,000 orders, 30,000 cart events) and confirmed 0 duplicate rows.
- **Blank Cells Fixed:** Filled the 21,408 blank `abandon_reason` cells in `p200_cart_events.csv` with `"Purchased"` so there are 0 blank cells remaining.
- **Dates & Text Fixed:** Converted `order_date` and `event_date` from text into proper `datetime` format and trimmed extra spaces from text columns.
- **New Columns Added:** Added `delivery_delay_min` (`delivery_minutes - promised_minutes`) and `is_late` (`1` if `delivery_minutes > 45`, else `0`) in `p200_orders_clean.csv` for Week 2 analysis.
