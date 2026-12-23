# How to calculate a conversion rate correctly

> Companion code for [How to calculate a conversion rate correctly](https://analyticsmadesimple.com/tutorials/conversion-math-without-magic/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A toy conversion you can recompute

Here is a SQL (the standard language for asking a database for data) sketch for the honest 4.2%:

```sql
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
```

This query finds the eligible signups for one week, leaving out employees and bots, then counts how many of them paid within 14 days and divides by the eligible count. The comment lines at the top state the rule, so a reviewer can check the query against it line by line.

---

Full explanation: [How to calculate a conversion rate correctly](https://analyticsmadesimple.com/tutorials/conversion-math-without-magic/)
