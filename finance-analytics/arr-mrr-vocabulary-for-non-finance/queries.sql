-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: What are ARR and MRR? Recurring revenue explained for non-finance people (https://analyticsmadesimple.com/tutorials/arr-mrr-vocabulary-for-non-finance/)
-- License: MIT

SELECT
  DATE '2026-02-28' AS as_of_date,
  SUM(monthly_recurring_amount) AS mrr,
  SUM(monthly_recurring_amount) * 12 AS arr
FROM subscriptions
WHERE status = 'active'
  AND plan_type = 'recurring'
  AND trial_flag = FALSE
  AND as_of_date BETWEEN start_date AND COALESCE(end_date, DATE '9999-12-31');
