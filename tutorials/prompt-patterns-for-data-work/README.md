# How to write AI prompts for data analysis work

> Companion code for [How to write AI prompts for data analysis work](https://analyticsmadesimple.com/tutorials/prompt-patterns-for-data-work/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Strong prompt

A reasonable draft response would look like the query below. It is illustrative SQL that you would still run and check.

```sql
SELECT
  r.region_name,
  SUM(o.gross_amount_usd - o.discount_usd) AS net_revenue_usd
FROM fct_orders AS o
JOIN dim_region AS r
  ON o.region_code = r.region_code
WHERE o.is_test = false
  AND o.order_ts_utc >= TIMESTAMP '2026-01-01 00:00:00'
  AND o.order_ts_utc < TIMESTAMP '2026-02-01 00:00:00'
GROUP BY r.region_name
ORDER BY net_revenue_usd DESC;
```

This query adds up net revenue (gross amount minus discounts) for each region in January 2026, leaves out test orders, and lists the regions from highest to lowest. It uses only the one agreed revenue definition, which is what makes the answer comparable to other reports.

---

Full explanation: [How to write AI prompts for data analysis work](https://analyticsmadesimple.com/tutorials/prompt-patterns-for-data-work/)
