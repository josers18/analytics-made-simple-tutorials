-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to tell when business data is clean enough to make a decision (https://analyticsmadesimple.com/tutorials/good-enough-vs-perfect-data/)
-- License: MIT

-- Sketch: how big is the known mess before we quote churn?
WITH base AS (
  SELECT
    customer_id,
    plan_type,
    canceled_at,
    is_trial,
    refunded_at
  FROM analytics.customers
  WHERE as_of_date = DATE '2026-07-01'
),
flags AS (
  SELECT
    COUNT(*) AS n_customers,
    COUNT(*) FILTER (WHERE is_trial) AS n_trials_mixed,
    COUNT(*) FILTER (WHERE refunded_at IS NOT NULL) AS n_refunds,
    COUNT(*) FILTER (WHERE canceled_at IS NOT NULL) AS n_canceled
  FROM base
  WHERE plan_type <> 'internal'
)
SELECT
  n_customers,
  n_canceled,
  ROUND(100.0 * n_canceled / NULLIF(n_customers, 0), 1) AS churn_pct_raw,
  ROUND(100.0 * n_trials_mixed / NULLIF(n_customers, 0), 1) AS trial_mix_pct,
  ROUND(100.0 * n_refunds / NULLIF(n_customers, 0), 1) AS refund_pct
FROM flags;
