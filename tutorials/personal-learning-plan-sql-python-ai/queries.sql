-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: Building a personal learning plan: SQL to Python to AI (https://analyticsmadesimple.com/tutorials/personal-learning-plan-sql-python-ai/)
-- License: MIT

WITH order_facts AS (
  SELECT
    o.order_id,
    o.customer_id,
    DATE_TRUNC('week', o.order_ts) AS order_week,
    o.order_amount
  FROM orders o
  WHERE o.status = 'completed'
),
customer_weeks AS (
  SELECT
    customer_id,
    order_week,
    SUM(order_amount) AS revenue,
    COUNT(*) AS orders
  FROM order_facts
  GROUP BY 1, 2
)
SELECT
  order_week,
  COUNT(DISTINCT customer_id) AS active_customers,
  SUM(revenue) AS weekly_revenue,
  SUM(CASE WHEN orders >= 2 THEN 1 ELSE 0 END) AS multi_order_customers
FROM customer_weeks
GROUP BY 1
ORDER BY 1;
