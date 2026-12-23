-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to calculate a conversion rate correctly (https://analyticsmadesimple.com/tutorials/conversion-math-without-magic/)
-- License: MIT

-- Eligible: signups in cohort week, quality filters applied upstream
-- Success: first paid subscription within 14 days of signup
-- Report only when cohort_week_end + 14 days <= current_date

WITH eligible AS (
  SELECT user_id, signup_at
  FROM analytics.user_signups
  WHERE cohort_week = DATE '2026-09-29'
    AND is_employee = FALSE
    AND is_bot = FALSE
),
success AS (
  SELECT e.user_id
  FROM eligible e
  JOIN analytics.subscriptions s
    ON s.user_id = e.user_id
   AND s.first_paid_at >= e.signup_at
   AND s.first_paid_at < e.signup_at + INTERVAL '14' DAY
   AND s.counts_as_paid = TRUE
  GROUP BY 1
)
SELECT
  (SELECT COUNT(*) FROM eligible) AS eligible_users,
  (SELECT COUNT(*) FROM success) AS converted_users,
  1.0 * (SELECT COUNT(*) FROM success)
    / NULLIF((SELECT COUNT(*) FROM eligible), 0) AS conversion_rate;
