-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: What is dbt? How it turns raw warehouse data into clean tables (https://analyticsmadesimple.com/tutorials/what-is-dbt-conceptually/)
-- License: MIT

SELECT
  DATE(order_ts) AS order_date,
  channel,
  COUNT(*) AS order_count,
  SUM(amount) AS revenue
FROM {{ ref('int_orders_enriched') }}
WHERE status = 'PAID'
GROUP BY 1, 2;
