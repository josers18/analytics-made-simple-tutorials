# How to automate data validation checks so bad data never reaches your reports

> Companion code for [How to automate data validation checks so bad data never reaches your reports](https://analyticsmadesimple.com/tutorials/validation-checks-you-can-automate/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Referential integrity without enterprise theater

You do not need the database to enforce foreign keys on every analytics table to care about this. You need a daily query that counts orphans, meaning child rows with no parent, and fails when the count passes a threshold. The threshold is often zero for core tables, or a tiny rate where records are marked deleted instead of removed.

```sql
-- Orphan orders: customer_id not found in customers dimension
SELECT
  COUNT(*) AS orphan_orders
FROM analytics.orders_fact o
LEFT JOIN analytics.customers_dim c
  ON c.customer_id = o.customer_id
WHERE c.customer_id IS NULL
  AND o.order_date >= CURRENT_DATE - INTERVAL '7' DAY;

-- Soft-delete aware version: parent exists but is inactive
SELECT
  COUNT(*) AS orders_pointing_at_inactive_customers
FROM analytics.orders_fact o
JOIN analytics.customers_dim c
  ON c.customer_id = o.customer_id
WHERE c.is_active = FALSE
  AND o.order_date >= CURRENT_DATE - INTERVAL '7' DAY;
```

**Example output.**

## Freshness: timeliness you can measure

Set a freshness promise, often called a service level agreement (SLA), that matches the decision. An hourly operations board may need data less than 90 minutes old, while a weekly executive pack may tolerate a one-day delay. The clock rules from the earlier post on time zones still apply, because freshness in universal time (UTC, the world's standard time zone) and freshness by local business day can disagree near midnight.

```sql
SELECT
  MAX(ordered_at_utc) AS max_event_utc,
  MAX(loaded_at_utc) AS max_load_utc,
  EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - MAX(ordered_at_utc))) / 3600.0
    AS event_lag_hours,
  EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - MAX(loaded_at_utc))) / 3600.0
    AS load_lag_hours
FROM analytics.orders_fact
WHERE order_date >= CURRENT_DATE - INTERVAL '3' DAY;
```

This query looks at the last three days of orders and reports the newest order time, the newest load time, and how many hours old each one is. A large gap in the first number means orders stopped arriving; a gap in the second means the loading job stopped.

## SQL twin for the same ideas

When you run this toy example, the uniqueness, empty-value, and referential checks should fail, and that is the point. A green suite on dirty data is a liability. Wire `SystemExit` or an equivalent failure status into your scheduler, so a red run blocks the “data ready” message in your team chat.

```sql
-- Bundle check outputs into one result set for a log table
WITH metrics AS (
  SELECT
    (SELECT COUNT(*) FROM analytics.orders_fact
      WHERE order_date = DATE '2024-06-11') AS rows_yesterday,
    (SELECT COUNT(*) - COUNT(DISTINCT order_id)
      FROM analytics.orders_fact
      WHERE order_date >= DATE '2024-06-01') AS duplicate_order_id_extra_rows,
    (SELECT AVG(CASE WHEN amount IS NULL THEN 1.0 ELSE 0.0 END)
      FROM analytics.orders_fact
      WHERE order_date >= DATE '2024-06-01') AS null_amount_rate,
    (SELECT COUNT(*)
      FROM analytics.orders_fact o
      LEFT JOIN analytics.customers_dim c ON c.customer_id = o.customer_id
      WHERE c.customer_id IS NULL
        AND o.order_date >= DATE '2024-06-01') AS orphan_orders
)
SELECT
  *,
  CASE WHEN rows_yesterday > 0 THEN 'PASS' ELSE 'FAIL' END AS row_count_status,
  CASE WHEN duplicate_order_id_extra_rows = 0 THEN 'PASS' ELSE 'FAIL' END AS uniqueness_status,
  CASE WHEN null_amount_rate = 0 THEN 'PASS' ELSE 'FAIL' END AS null_status,
  CASE WHEN orphan_orders = 0 THEN 'PASS' ELSE 'FAIL' END AS referential_status
FROM metrics;
```

---

Full explanation: [How to automate data validation checks so bad data never reaches your reports](https://analyticsmadesimple.com/tutorials/validation-checks-you-can-automate/)
