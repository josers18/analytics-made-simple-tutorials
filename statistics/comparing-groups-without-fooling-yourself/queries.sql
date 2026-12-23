-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to compare customer groups without fooling yourself (https://analyticsmadesimple.com/tutorials/comparing-groups-without-fooling-yourself/)
-- License: MIT

SELECT
  plan_tier,
  user_segment,
  COUNT(*) AS users,
  SUM(converted_annual) AS conversions,
  ROUND(100.0 * SUM(converted_annual) / COUNT(*), 1) AS conv_pct
FROM annual_billing_eligible
WHERE eligible_date BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
  AND country IN ('US', 'CA', 'GB')  -- shared frame
GROUP BY 1, 2
ORDER BY 1, 2;
