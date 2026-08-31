-- Customer Shopping Behavior Analysis
-- Works with MySQL 8+ after importing cleaned_customer_shopping_behavior.csv

CREATE DATABASE IF NOT EXISTS customer_analytics;
USE customer_analytics;

-- Import the cleaned CSV into a table named shopping_behavior.
-- If using MySQL Workbench, use Table Data Import Wizard.

-- 1. Total revenue
SELECT ROUND(SUM(purchase_amount),2) AS total_revenue
FROM shopping_behavior;

-- 2. Revenue by gender
SELECT gender, ROUND(SUM(purchase_amount),2) AS revenue
FROM shopping_behavior
GROUP BY gender
ORDER BY revenue DESC;

-- 3. Revenue by category
SELECT category, ROUND(SUM(purchase_amount),2) AS revenue
FROM shopping_behavior
GROUP BY category
ORDER BY revenue DESC;

-- 4. Top 5 products by average rating
SELECT item_purchased, ROUND(AVG(review_rating),2) AS avg_rating
FROM shopping_behavior
GROUP BY item_purchased
ORDER BY avg_rating DESC
LIMIT 5;

-- 5. Subscription comparison
SELECT subscription_status,
       COUNT(*) AS customers,
       ROUND(SUM(purchase_amount),2) AS revenue,
       ROUND(AVG(purchase_amount),2) AS avg_purchase
FROM shopping_behavior
GROUP BY subscription_status;

-- 6. Age-group revenue
SELECT age_group, ROUND(SUM(purchase_amount),2) AS revenue
FROM shopping_behavior
GROUP BY age_group
ORDER BY revenue DESC;

-- 7. Discount usage
SELECT discount_applied, COUNT(*) AS transactions,
       ROUND(AVG(purchase_amount),2) AS avg_purchase
FROM shopping_behavior
GROUP BY discount_applied;

-- 8. Shipping analysis
SELECT shipping_type, COUNT(*) AS transactions,
       ROUND(AVG(purchase_amount),2) AS avg_purchase
FROM shopping_behavior
GROUP BY shipping_type
ORDER BY avg_purchase DESC;

-- 9. Payment method analysis
SELECT payment_method, COUNT(*) AS transactions,
       ROUND(SUM(purchase_amount),2) AS revenue
FROM shopping_behavior
GROUP BY payment_method
ORDER BY revenue DESC;

-- 10. Customer loyalty segments
SELECT
 CASE
   WHEN previous_purchases = 1 THEN 'New'
   WHEN previous_purchases BETWEEN 2 AND 10 THEN 'Returning'
   ELSE 'Loyal'
 END AS customer_segment,
 COUNT(*) AS customers,
 ROUND(SUM(purchase_amount),2) AS revenue
FROM shopping_behavior
GROUP BY customer_segment
ORDER BY revenue DESC;
