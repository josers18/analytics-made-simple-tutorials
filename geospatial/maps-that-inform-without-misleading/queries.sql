-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to make data maps that inform without misleading people (https://analyticsmadesimple.com/tutorials/maps-that-inform-without-misleading/)
-- License: MIT

SELECT
  r.region_id,
  r.region_name,
  COUNT(o.order_id) AS orders,
  h.households,
  COUNT(o.order_id) * 1000.0 / NULLIF(h.households, 0) AS orders_per_1k_hh
FROM regions r
LEFT JOIN households h ON h.region_id = r.region_id
LEFT JOIN orders o
  ON o.region_id = r.region_id
 AND o.order_date BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
GROUP BY r.region_id, r.region_name, h.households;

SELECT *
FROM region_rates
WHERE orders >= 100  -- suppress fluky high rates on tiny volume
ORDER BY orders_per_1k_hh DESC;
