-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: When maps and location data actually help your analysis (https://analyticsmadesimple.com/tutorials/when-geospatial-analysis-helps/)
-- License: MIT

SELECT
  grid_cell_id,
  COUNT(*) AS orders,
  AVG(CASE WHEN is_covered THEN 1.0 ELSE 0.0 END) AS coverage_rate
FROM order_coverage
GROUP BY grid_cell_id
HAVING COUNT(*) >= 5;
