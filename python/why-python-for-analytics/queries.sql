-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: Why Python for analytics (and when to stay in SQL or Sheets) (https://analyticsmadesimple.com/tutorials/why-python-for-analytics/)
-- License: MIT

SELECT
  region,
  SUM(revenue) AS total_revenue
FROM orders
GROUP BY region
HAVING SUM(revenue) > 10000
ORDER BY total_revenue DESC;
