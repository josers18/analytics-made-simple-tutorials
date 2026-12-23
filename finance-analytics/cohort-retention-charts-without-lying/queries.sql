-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to build cohort retention charts that don't mislead (https://analyticsmadesimple.com/tutorials/cohort-retention-charts-without-lying/)
-- License: MIT

WITH base AS (
  SELECT account_id, DATE_TRUNC('month', first_paid_at) AS cohort_month
  FROM accounts
  WHERE first_paid_at IS NOT NULL
),
aged AS (
  SELECT
    b.cohort_month,
    b.account_id,
    DATE_DIFF('month', b.cohort_month, d.month_start) AS age_month,
    d.is_paying
  FROM base b
  JOIN account_month d
    ON d.account_id = b.account_id
)
SELECT
  cohort_month,
  age_month,
  COUNT(*) AS accounts_observed,
  AVG(CASE WHEN is_paying THEN 1.0 ELSE 0.0 END) AS logo_retention
FROM aged
WHERE age_month >= 0
  AND cohort_month + INTERVAL '1' MONTH * age_month
      <= DATE '2026-04-30'  -- only completed ages
GROUP BY 1, 2
ORDER BY 1, 2;
