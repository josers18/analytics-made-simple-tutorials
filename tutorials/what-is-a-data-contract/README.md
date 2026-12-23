# What is a data contract?

> Companion code for [What is a data contract?](https://analyticsmadesimple.com/tutorials/what-is-a-data-contract/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Enforcement sketch

Producers can validate events before they load them, and consumers can add tests inside the warehouse. These are example SQL (the standard language for asking a database questions) checks a consumer could run after each load:

```sql
-- uniqueness
SELECT order_id, COUNT(*) AS n
FROM analytics.orders_v1
GROUP BY 1
HAVING COUNT(*) > 1;

-- nulls on required fields
SELECT
  COUNT(*) AS rows,
  COUNT(order_id) AS order_id_nonnull,
  COUNT(customer_id) AS customer_id_nonnull,
  COUNT(amount_cents) AS amount_nonnull
FROM analytics.orders_v1
WHERE order_ts_utc >= CURRENT_DATE - INTERVAL '1 day';

-- freshness proxy: max timestamp should be recent for daily batch
SELECT MAX(order_ts_utc) AS max_order_ts
FROM analytics.orders_v1;
```

The first query lists any order_id that appears more than once, which breaks the promise of one row per order. The second counts how many of the last day's rows are missing a required field. The third shows the newest timestamp, so a table that stopped loading stands out.

---

Full explanation: [What is a data contract?](https://analyticsmadesimple.com/tutorials/what-is-a-data-contract/)
