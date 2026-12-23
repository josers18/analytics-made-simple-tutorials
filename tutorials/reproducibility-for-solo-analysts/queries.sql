-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to make your data analysis reproducible when you work alone (https://analyticsmadesimple.com/tutorials/reproducibility-for-solo-analysts/)
-- License: MIT

WITH base AS (
  SELECT
    c.customer_id,
    c.segment,
    c.first_paid_date,
    c.last_paid_activity_date
  FROM analytics.snap_customers_20260331 c
  WHERE c.first_paid_date <= DATE '2026-03-31' - INTERVAL '14 days'
),
labeled AS (
  SELECT
    customer_id,
    segment,
    CASE
      WHEN last_paid_activity_date
        < DATE '2026-03-31' - INTERVAL '28 days'
      THEN 1 ELSE 0
    END AS churned_flag
  FROM base
)
SELECT
  segment,
  COUNT(*) AS customers,
  SUM(churned_flag) AS churned,
  SUM(churned_flag) * 1.0 / COUNT(*) AS logo_churn_rate
FROM labeled
GROUP BY 1
ORDER BY 1;
