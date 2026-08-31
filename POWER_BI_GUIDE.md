# Power BI Dashboard Guide

1. Open Power BI Desktop.
2. Get Data → Text/CSV.
3. Select `data/cleaned_customer_shopping_behavior.csv`.
4. Create KPI cards:
   - Total Revenue = SUM(purchase_amount)
   - Avg Purchase = AVERAGE(purchase_amount)
   - Avg Rating = AVERAGE(review_rating)
5. Add visuals:
   - Revenue by Category
   - Revenue by Gender
   - Revenue by Age Group
   - Revenue by Subscription Status
   - Revenue by Payment Method
6. Add slicers:
   - Category
   - Gender
   - Season
   - Subscription Status
   - Shipping Type
7. Save as `dashboard/Customer_Shopping_Behavior.pbix`.

The Power BI file is binary and is intentionally not generated here; build it from the supplied cleaned CSV using this guide.
