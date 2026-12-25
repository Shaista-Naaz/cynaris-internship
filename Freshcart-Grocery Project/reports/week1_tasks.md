# FreshCart Grocery - Week 1 Notes

## Task 1: Project Summary

1. FreshCart Grocery wants us to check 6 months of online order data to find peak order hours, the most abandoned products, and very late deliveries.
2. The company is a growing grocery business (the brief mentions Mumbai, while the dataset covers Bengaluru, Pune, Hyderabad, and Chennai) and wants to improve orders and delivery times.
3. For the main dashboard, I will make a Power BI or Tableau screen with 4 KPI cards and a weekly trend line.
4. I will also make a short 5-slide presentation summarizing the main findings and practical suggestions.
5. The project is complete when the dashboard works with city filters, 3 clear suggestions are written down, the deck is saved as a PDF, and daily data refreshes are set up.

## Task 2: Data Files Check

### 1. `p200_orders.csv` (14,000 rows, 9 columns)

- **Columns:** `order_id`, `order_date`, `order_hour`, `city`, `customer_id`, `promised_minutes`, `delivery_minutes`, `order_value_inr`, `delivery_rating`
- **What I found:** No blank cells and no duplicate rows. `order_date` was saved as text instead of a date, and `delivery_minutes` goes up to 240 minutes (even though promised time is 45 minutes). These unusually late deliveries need further investigation to identify delivery performance issues.
- **Where I will use it:** Main 4 KPIs, city filter, weekly trend chart, peak ordering hours (`order_hour`), and late delivery checks.

### 2. `p200_cart_events.csv` (30,000 rows, 7 columns)

- **Columns:** `event_id`, `event_date`, `city`, `sku_id`, `added_to_cart`, `purchased`, `abandon_reason`
- **What I found:** No duplicate rows. `abandon_reason` has 21,408 blank cells (71.36%), which only happen when `purchased = 1` (completed orders). These blank values are expected when an order is purchased, so they should not automatically be treated as errors.
- **Where I will use it:** Finding top abandoned items (`sku_id`, `purchased`), cart abandonment KPI, and suggestions to reduce cart drops.

### 3. `p200_skus.csv` (120 rows, 4 columns)

- **Columns:** `sku_id`, `sku_name`, `category`, `price_inr`
- **What I found:** No blank cells and no duplicates. Product prices are between Rs. 20 and Rs. 444.
- **Where I will use it:** Joining with `p200_cart_events.csv` using `sku_id` to see product names and categories.

### 4. `p200_cities.csv` (4 rows, 1 column) and `p200_data_dictionary.md`

- **What is inside:** List of the 4 cities (`Bengaluru`, `Pune`, `Hyderabad`, `Chennai`) and column notes explaining how the files connect via `city` and `sku_id`.
- **Where I will use it:** Making sure the city filter matches across all files.

## Task 3: Project Checklist by Week

- **Live dashboard with 4 KPIs and city filter (Week 3)**
  - **Proof:** Dashboard link and screenshots showing the city filter changing all 4 KPIs.
  - **Notes:** Use Total Revenue, Total Orders, Cart Abandonment Rate, and On-Time Delivery Rate.

- **3 actionable recommendations written down (Week 3 - Week 4)**
  - **Proof:** Suggestions written in the final report and presentation slides with supporting numbers.
  - **Notes:** Will write these after checking the Week 2 numbers.

- **5-slide presentation saved as PDF (Week 4)**
  - **Proof:** Exported PDF file uploaded to the portal.
  - **Notes:** Keep slides simple and easy to read.

- **Daily scheduled refresh for visuals (Week 4)**
  - **Proof:** Screenshot showing daily refresh turned on in the dashboard tool.
  - **Notes:** Need to check how daily auto-refresh works on free Tableau Public vs. Power BI.
