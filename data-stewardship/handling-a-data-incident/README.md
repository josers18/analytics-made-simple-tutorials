# Handling a data incident

> Companion code for [Handling a data incident](https://analyticsmadesimple.com/tutorials/handling-a-data-incident/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: Finance close versus the executive tile

In hours 1 to 4, you pin down the problem statement, which is a gap of about 18% for the calendar day before. You do not yet say "marketing double counted." Instead you run the check board with a few short queries against the warehouse. A query is a written question you send to a database.

```sql
-- Freshness: latest order event in the mart used by the tile
SELECT
  MAX(order_ts) AS max_order_ts,
  MAX(loaded_at) AS max_loaded_at,
  COUNT(*) AS row_count_yest
FROM analytics.fct_orders_daily
WHERE order_date = CURRENT_DATE - INTERVAL '1' DAY;

-- Expected by 07:00 local: max_order_ts through end of yesterday
-- Example result: max_order_ts is two days ago; row_count_yest = 0

-- Volume band: compare to same weekday last 4 weeks
SELECT
  order_date,
  COUNT(*) AS orders,
  SUM(net_amount) AS net_revenue
FROM analytics.fct_orders_daily
WHERE order_date >= CURRENT_DATE - INTERVAL '35' DAY
GROUP BY 1
ORDER BY 1;
```

In this example, the reporting table has **zero** rows for "yesterday," but the tile still shows $1.18M. That is a second warning sign. You dig into the dashboard tool's definition and find that the tile was set to show the "last non-empty day" after an old outage. It quietly redisplayed the prior day under the label "yesterday."

---

Full explanation: [Handling a data incident](https://analyticsmadesimple.com/tutorials/handling-a-data-incident/)
