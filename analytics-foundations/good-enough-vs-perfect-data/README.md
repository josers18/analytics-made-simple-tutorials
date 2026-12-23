# How to tell when business data is clean enough to make a decision

> Companion code for [How to tell when business data is clean enough to make a decision](https://analyticsmadesimple.com/tutorials/good-enough-vs-perfect-data/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A lightweight SQL quality sketch

You do not need a full data-monitoring platform to refuse false precision. A few checks on the extract you are about to trust go a long way. The query below is written in SQL, the standard language for asking databases questions. It counts rows, flags known junk, and measures how big the junk is compared with the total.

```sql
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
```

If `trial_mix_pct` is 0.2%, you can usually quote a single number and mention the small leftover. If it is 12%, you either clean first or report a cleaned and a raw number side by side. The query is not magic, and the decision rule behind it is this: **size the bias before you narrate the metric.**

---

Full explanation: [How to tell when business data is clean enough to make a decision](https://analyticsmadesimple.com/tutorials/good-enough-vs-perfect-data/)
