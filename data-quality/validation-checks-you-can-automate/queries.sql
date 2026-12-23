-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to automate data validation checks so bad data never reaches your reports (https://analyticsmadesimple.com/tutorials/validation-checks-you-can-automate/)
-- License: MIT

-- Orphan orders: customer_id not found in customers dimension
SELECT
  COUNT(*) AS orphan_orders
FROM analytics.orders_fact o
LEFT JOIN analytics.customers_dim c
  ON c.customer_id = o.customer_id
WHERE c.customer_id IS NULL
  AND o.order_date >= CURRENT_DATE - INTERVAL '7' DAY;

-- Soft-delete aware version: parent exists but is inactive
SELECT
  COUNT(*) AS orders_pointing_at_inactive_customers
FROM analytics.orders_fact o
JOIN analytics.customers_dim c
  ON c.customer_id = o.customer_id
WHERE c.is_active = FALSE
  AND o.order_date >= CURRENT_DATE - INTERVAL '7' DAY;

SELECT
  MAX(ordered_at_utc) AS max_event_utc,
  MAX(loaded_at_utc) AS max_load_utc,
  EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - MAX(ordered_at_utc))) / 3600.0
    AS event_lag_hours,
  EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - MAX(loaded_at_utc))) / 3600.0
    AS load_lag_hours
FROM analytics.orders_fact
WHERE order_date >= CURRENT_DATE - INTERVAL '3' DAY;

-- Bundle check outputs into one result set for a log table
WITH metrics AS (
  SELECT
    (SELECT COUNT(*) FROM analytics.orders_fact
      WHERE order_date = DATE '2024-06-11') AS rows_yesterday,
    (SELECT COUNT(*) - COUNT(DISTINCT order_id)
      FROM analytics.orders_fact
      WHERE order_date >= DATE '2024-06-01') AS duplicate_order_id_extra_rows,
    (SELECT AVG(CASE WHEN amount IS NULL THEN 1.0 ELSE 0.0 END)
      FROM analytics.orders_fact
      WHERE order_date >= DATE '2024-06-01') AS null_amount_rate,
    (SELECT COUNT(*)
      FROM analytics.orders_fact o
      LEFT JOIN analytics.customers_dim c ON c.customer_id = o.customer_id
      WHERE c.customer_id IS NULL
        AND o.order_date >= DATE '2024-06-01') AS orphan_orders
)
SELECT
  *,
  CASE WHEN rows_yesterday > 0 THEN 'PASS' ELSE 'FAIL' END AS row_count_status,
  CASE WHEN duplicate_order_id_extra_rows = 0 THEN 'PASS' ELSE 'FAIL' END AS uniqueness_status,
  CASE WHEN null_amount_rate = 0 THEN 'PASS' ELSE 'FAIL' END AS null_status,
  CASE WHEN orphan_orders = 0 THEN 'PASS' ELSE 'FAIL' END AS referential_status
FROM metrics;
