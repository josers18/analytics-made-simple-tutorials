# What is dbt? How it turns raw warehouse data into clean tables

> Companion code for [What is dbt? How it turns raw warehouse data into clean tables](https://analyticsmadesimple.com/tutorials/what-is-dbt-conceptually/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: a tiny orders path

An intermediate model might join customers and filter to paid statuses. A mart then adds things up by day and channel.

```sql
SELECT
  DATE(order_ts) AS order_date,
  channel,
  COUNT(*) AS order_count,
  SUM(amount) AS revenue
FROM {{ ref('int_orders_enriched') }}
WHERE status = 'PAID'
GROUP BY 1, 2;
```

Next is conceptual YAML for tests on the staging model. It shows schema (the expected fields and their types) tests and not a full file.

---

Full explanation: [What is dbt? How it turns raw warehouse data into clean tables](https://analyticsmadesimple.com/tutorials/what-is-dbt-conceptually/)
