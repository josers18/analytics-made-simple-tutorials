-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to summarize data with groupby in pandas (https://analyticsmadesimple.com/tutorials/pandas-aggregations-groupby/)
-- License: MIT

SELECT
  region,
  SUM(revenue) AS total_revenue,
  AVG(revenue) AS avg_revenue,
  COUNT(*) AS order_count
FROM orders
GROUP BY region
ORDER BY total_revenue DESC;
