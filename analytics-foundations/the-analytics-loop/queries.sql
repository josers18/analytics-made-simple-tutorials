-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to make sure every data analysis leads to a business decision (https://analyticsmadesimple.com/tutorials/the-analytics-loop/)
-- License: MIT

-- Question: late ground packages by warehouse (last 8 complete weeks)
-- Grain: one row per package
-- Definition: late if delivery_date > ship_date + 2 days
SELECT
  warehouse_code,
  DATE_TRUNC('week', ship_date) AS week_start,
  COUNT(*) AS packages,
  COUNT(*) FILTER (
    WHERE delivery_date IS NOT NULL
      AND delivery_date > ship_date + INTERVAL '2 days'
  ) AS late_packages,
  ROUND(
    100.0 * COUNT(*) FILTER (
      WHERE delivery_date IS NOT NULL
        AND delivery_date > ship_date + INTERVAL '2 days'
    ) / NULLIF(COUNT(*), 0),
    1
  ) AS late_rate_pct
FROM shipments
WHERE service_level = 'ground'
  AND is_test = FALSE
  AND is_cancelled = FALSE
  AND ship_date >= CURRENT_DATE - INTERVAL '8 weeks'
  AND ship_date < DATE_TRUNC('week', CURRENT_DATE)
GROUP BY 1, 2
ORDER BY 1, 2;
