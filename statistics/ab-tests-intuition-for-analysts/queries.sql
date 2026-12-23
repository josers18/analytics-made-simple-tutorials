-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: A/B tests intuition for analysts (https://analyticsmadesimple.com/tutorials/ab-tests-intuition-for-analysts/)
-- License: MIT

SELECT
  variant,
  COUNT(DISTINCT user_id) AS users,
  COUNT(DISTINCT CASE WHEN purchased = 1 THEN user_id END) AS buyers,
  ROUND(
    100.0 * COUNT(DISTINCT CASE WHEN purchased = 1 THEN user_id END)
      / COUNT(DISTINCT user_id),
    2
  ) AS purchase_rate_pct
FROM exp_checkout_copy_exposure e
LEFT JOIN exp_checkout_copy_outcomes o
  USING (user_id, variant)
WHERE e.first_exposed_at >= TIMESTAMP '2026-09-01'
  AND e.first_exposed_at <  TIMESTAMP '2026-09-22'
GROUP BY variant
ORDER BY variant;
