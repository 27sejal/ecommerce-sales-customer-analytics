-- E-Commerce Sales & Customer Analytics
-- SQLite queries. Import the generated CSVs as tables named:
-- orders, order_items, customers, products.
-- Revenue queries below use Delivered orders only.

-- 1. Overall business KPIs
SELECT COUNT(DISTINCT o.order_id) AS delivered_orders,
       ROUND(SUM(oi.line_revenue), 2) AS total_revenue,
       ROUND(SUM(oi.line_revenue) / COUNT(DISTINCT o.order_id), 2) AS average_order_value
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.order_status = 'Delivered';

-- 2. Monthly revenue trend
SELECT strftime('%Y-%m', o.order_date) AS order_month,
       ROUND(SUM(oi.line_revenue), 2) AS revenue
FROM orders o JOIN order_items oi USING (order_id)
WHERE o.order_status = 'Delivered'
GROUP BY order_month ORDER BY order_month;

-- 3. Revenue by category
SELECT p.category, ROUND(SUM(oi.line_revenue), 2) AS revenue
FROM order_items oi
JOIN orders o USING (order_id)
JOIN products p USING (product_id)
WHERE o.order_status = 'Delivered'
GROUP BY p.category ORDER BY revenue DESC;

-- 4. Top 10 products
SELECT p.product_name, SUM(oi.quantity) AS units_sold,
       ROUND(SUM(oi.line_revenue), 2) AS revenue
FROM order_items oi
JOIN orders o USING (order_id)
JOIN products p USING (product_id)
WHERE o.order_status = 'Delivered'
GROUP BY p.product_id, p.product_name
ORDER BY revenue DESC LIMIT 10;

-- 5. Repeat-purchase customers
WITH customer_orders AS (
  SELECT o.customer_id, COUNT(DISTINCT o.order_id) AS order_count
  FROM orders o WHERE o.order_status = 'Delivered'
  GROUP BY o.customer_id
)
SELECT COUNT(*) AS customers,
       SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) AS repeat_customers,
       ROUND(100.0 * SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) / COUNT(*), 2)
         AS repeat_customer_percent
FROM customer_orders;

-- 6. Customer lifetime revenue ranking (window function)
WITH customer_revenue AS (
  SELECT o.customer_id, SUM(oi.line_revenue) AS lifetime_revenue
  FROM orders o JOIN order_items oi USING (order_id)
  WHERE o.order_status = 'Delivered'
  GROUP BY o.customer_id
)
SELECT customer_id, ROUND(lifetime_revenue, 2) AS lifetime_revenue,
       DENSE_RANK() OVER (ORDER BY lifetime_revenue DESC) AS revenue_rank
FROM customer_revenue ORDER BY revenue_rank LIMIT 20;

-- 7. Delivery performance by city
SELECT c.city, ROUND(AVG(o.delivery_days), 2) AS avg_delivery_days,
       COUNT(DISTINCT o.order_id) AS delivered_orders
FROM orders o JOIN customers c USING (customer_id)
WHERE o.order_status = 'Delivered'
GROUP BY c.city ORDER BY avg_delivery_days;

-- 8. Cancellation and return rate
SELECT order_status, COUNT(*) AS orders,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM orders), 2) AS order_share_percent
FROM orders GROUP BY order_status ORDER BY orders DESC;
