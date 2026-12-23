# What are ARR and MRR? Recurring revenue explained for non-finance people

> Companion code for [What are ARR and MRR? Recurring revenue explained for non-finance people](https://analyticsmadesimple.com/tutorials/arr-mrr-vocabulary-for-non-finance/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: three dashboards, one company

A tiny pseudo-calculation for finance-style MRR on one day might look like the SQL (the standard language for asking a database for data) sketch below, where each row is one subscription.

```sql
SELECT
  DATE '2026-02-28' AS as_of_date,
  SUM(monthly_recurring_amount) AS mrr,
  SUM(monthly_recurring_amount) * 12 AS arr
FROM subscriptions
WHERE status = 'active'
  AND plan_type = 'recurring'
  AND trial_flag = FALSE
  AND as_of_date BETWEEN start_date AND COALESCE(end_date, DATE '9999-12-31');
```

That sketch still hides hard choices, such as how `monthly_recurring_amount` is built, whether seats are prorated mid-month, and whether `end_date` means a cancel was requested or access was actually revoked. The point of the sketch is not production code. It is a checklist of conditions that you can demand in a metric spec.

---

Full explanation: [What are ARR and MRR? Recurring revenue explained for non-finance people](https://analyticsmadesimple.com/tutorials/arr-mrr-vocabulary-for-non-finance/)
