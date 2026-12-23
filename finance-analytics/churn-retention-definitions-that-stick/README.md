# How to define customer churn and retention so everyone agrees

> Companion code for [How to define customer churn and retention so everyone agrees](https://analyticsmadesimple.com/tutorials/churn-retention-definitions-that-stick/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A small example where the story splits

Here is a query sketch that forces each piece into its own column:

```sql
SELECT
  SUM(start_mrr) AS start_mrr,
  SUM(CASE WHEN end_mrr = 0 THEN start_mrr ELSE 0 END) AS churned_mrr,
  SUM(CASE WHEN end_mrr > 0 AND end_mrr < start_mrr
           THEN start_mrr - end_mrr ELSE 0 END) AS contraction_mrr,
  SUM(CASE WHEN end_mrr > start_mrr
           THEN end_mrr - start_mrr ELSE 0 END) AS expansion_mrr
FROM account_mrr_snapshot
WHERE cohort_month = DATE '2026-04-01';
```

Real systems have to handle mid-month changes, partial months, and accounts that belong to a parent company. Treat this sketch as a teaching scaffold. Its job is to keep the loss pieces separate from the expansion piece until the moment you combine them into NRR.

---

Full explanation: [How to define customer churn and retention so everyone agrees](https://analyticsmadesimple.com/tutorials/churn-retention-definitions-that-stick/)
