-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: Selecting, filtering, and sorting in pandas (https://analyticsmadesimple.com/tutorials/pandas-select-filter-sort/)
-- License: MIT

SELECT
  order_id,
  region,
  revenue
FROM orders
WHERE region IN ('East', 'West')
  AND revenue > 4000
ORDER BY revenue DESC;
