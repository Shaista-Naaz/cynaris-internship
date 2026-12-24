# FreshCart Grocery - Week 1 Project Notes

## Task 1: Project Brief Summary

1. FreshCart Grocery wants us to study 6 months of online order data to find peak ordering hours, the most abandoned or returned products, and unusually slow deliveries.
2. The company is a growing mid-sized online grocery business based in Mumbai, and this analysis will help their operations and sales teams improve daily performance.
3. For the main visual output, I need to build an interactive Power BI or Tableau dashboard with 4 key KPI cards and a weekly order trend line.
4. I also need to prepare a simple 5-slide presentation deck summarizing the main findings and practical suggestions for the team.
5. The project will be complete when the dashboard works with city filters, 3 clear recommendations are documented, the deck is exported as a PDF, and daily data refreshes are configured.

## Task 2: Data Pack Inventory

| File Name                   | Size (Rows x Cols)   | Important Columns                                                                                                                                           | Initial Check Notes                                                                                                                                   | Where It Will Be Used                                                         |
| :-------------------------- | :------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------- |
| `da_sales_transactions.csv` | 1,000 rows x 11 cols | `Transaction_ID`, `Date`, `Customer_ID`, `Product_ID`, `Category`, `Units`, `Unit_Price`, `Discount_Pct`, `Channel`, `City`, `Return_Flag`                  | No blank cells or exact duplicate rows found. Next, I will check date ranges, return flags (0/1), and negative or zero values.                        | Weekly trend line, city filter, peak ordering patterns, and return rate KPIs. |
| `da_product_catalogue.csv`  | 50 rows x 7 cols     | `Product_ID`, `Name`, `Category`, `MRP`, `COGS`, `Stock_Units`, `Avg_Monthly_Sales`                                                                         | No blank cells or exact duplicate rows found. Next, I will check that MRP is higher than COGS and all Product_IDs match the sales file.               | Product profit margins, stock status, and top-returned product analysis.      |
| `da_customer_profiles.csv`  | 200 rows x 10 cols   | `Customer_ID`, `City`, `Age_Band`, `Gender`, `Acquisition_Channel`, `First_Purchase_Date`, `Total_Orders`, `Total_Revenue`, `Last_Purchase_Date`, `Churned` | No blank cells or exact duplicate rows found. Next, I will check that last purchase dates are not before first purchase dates and verify churn flags. | Customer churn KPI, city-wise customer breakdown, and retention ideas.        |

## Task 3: Acceptance Criteria Plan

| Requirement                                | Target Week     | Proof to Submit                                                                                         | Questions / Things to Check                                                                 |
| :----------------------------------------- | :-------------- | :------------------------------------------------------------------------------------------------------ | :------------------------------------------------------------------------------------------ |
| Live dashboard with 4 KPIs and city filter | Week 3          | Public dashboard link plus screenshots showing the city filter working across all 4 KPIs.               | Decide the 4 main KPIs (Total Revenue, Total Orders, Return Rate, and Customer Churn Rate). |
| 3 actionable recommendations written down  | Week 3 - Week 4 | Recommendations section in the final report and presentation slides supported by numbers from the data. | Wait until Week 2 data analysis is finished so the suggestions match actual trends.         |
| 5-slide presentation submitted as PDF      | Week 4          | Exported PDF file (`FreshCart_Grocery_Deck.pdf`) uploaded to the portal.                                | Keep slides clean and easy to read without crowding text.                                   |
| Daily scheduled refresh for visuals        | Week 4          | Screenshot showing daily automatic refresh settings enabled on the BI tool.                             | Check how scheduled refresh works on free Tableau Public (via Google Sheets) vs. Power BI.  |
