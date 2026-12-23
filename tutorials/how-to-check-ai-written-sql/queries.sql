-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to Check AI-Written SQL Before You Ship It (https://analyticsmadesimple.com/tutorials/how-to-check-ai-written-sql/)
-- License: MIT

-- Risky: looks like "daily revenue" but is still order grain
SELECT
  order_date,
  customer_id,
  SUM(amount) AS revenue
FROM orders
GROUP BY order_date, customer_id;

-- Clear daily grain: one row per day
SELECT
  order_date,
  SUM(amount) AS revenue,
  COUNT(DISTINCT customer_id) AS customers
FROM orders
GROUP BY order_date
ORDER BY order_date;

-- Common AI slip: INNER JOIN drops customers with no orders
SELECT c.customer_id, c.name, SUM(o.amount) AS lifetime_value
FROM customers c
INNER JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_date >= '2024-01-01'
GROUP BY c.customer_id, c.name;

-- Safer: keep customers, filter dates on the join, scope tenant
SELECT
  c.customer_id,
  c.name,
  COALESCE(SUM(o.amount), 0) AS lifetime_value
FROM customers c
LEFT JOIN orders o
  ON o.customer_id = c.customer_id
 AND o.order_date >= DATE '2024-01-01'
 AND o.order_date <  DATE '2025-01-01'
WHERE c.tenant_id = :tenant_id
GROUP BY c.customer_id, c.name;

-- Draft check: one day + hard limit
SELECT
  order_id,
  customer_id,
  amount,
  order_date
FROM orders
WHERE order_date = DATE '2024-06-15'
  AND tenant_id = :tenant_id
ORDER BY order_id
LIMIT 100;

-- Spot-check aggregate for the same day
SELECT
  COUNT(*) AS order_count,
  COUNT(DISTINCT customer_id) AS customers,
  ROUND(SUM(amount), 2) AS revenue
FROM orders
WHERE order_date = DATE '2024-06-15'
  AND tenant_id = :tenant_id;
