# How to build cohort retention charts that don't mislead

> Companion code for [How to build cohort retention charts that don't mislead](https://analyticsmadesimple.com/tutorials/cohort-retention-charts-without-lying/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A worked example with four cohorts and an honest table first

Here is a toy sketch in SQL (the language for asking a database questions) that builds the same month-by-month logo retention table:

```sql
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
```

The filter on completed ages is what keeps the chart honest. Adjust the query to your own warehouse, because the idea matters more than the function names. Never compute month-6 retention for a cohort that is only three months old.

---

Full explanation: [How to build cohort retention charts that don't mislead](https://analyticsmadesimple.com/tutorials/cohort-retention-charts-without-lying/)
