-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to write AI prompts for data analysis work (https://analyticsmadesimple.com/tutorials/prompt-patterns-for-data-work/)
-- License: MIT

SELECT
  r.region_name,
  SUM(o.gross_amount_usd - o.discount_usd) AS net_revenue_usd
FROM fct_orders AS o
JOIN dim_region AS r
  ON o.region_code = r.region_code
WHERE o.is_test = false
  AND o.order_ts_utc >= TIMESTAMP '2026-01-01 00:00:00'
  AND o.order_ts_utc < TIMESTAMP '2026-02-01 00:00:00'
GROUP BY r.region_name
ORDER BY net_revenue_usd DESC;
