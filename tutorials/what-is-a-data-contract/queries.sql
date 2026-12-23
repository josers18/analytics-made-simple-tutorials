-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: What is a data contract? (https://analyticsmadesimple.com/tutorials/what-is-a-data-contract/)
-- License: MIT

-- uniqueness
SELECT order_id, COUNT(*) AS n
FROM analytics.orders_v1
GROUP BY 1
HAVING COUNT(*) > 1;

-- nulls on required fields
SELECT
  COUNT(*) AS rows,
  COUNT(order_id) AS order_id_nonnull,
  COUNT(customer_id) AS customer_id_nonnull,
  COUNT(amount_cents) AS amount_nonnull
FROM analytics.orders_v1
WHERE order_ts_utc >= CURRENT_DATE - INTERVAL '1 day';

-- freshness proxy: max timestamp should be recent for daily batch
SELECT MAX(order_ts_utc) AS max_order_ts
FROM analytics.orders_v1;
