-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: Common analytics traps (https://analyticsmadesimple.com/tutorials/common-analytics-traps/)
-- License: MIT

-- Smell test: if a join multiplies rows, aggregates can lie.
-- Count distinct keys before and after the join.
SELECT
  COUNT(*) AS row_count,
  COUNT(DISTINCT order_id) AS orders,
  SUM(amount) AS revenue_sum
FROM analytics.orders_joined_touches;
