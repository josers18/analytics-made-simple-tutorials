# How to make data maps that inform without misleading people

> Companion code for [How to make data maps that inform without misleading people](https://analyticsmadesimple.com/tutorials/maps-that-inform-without-misleading/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A worked example: counts versus rates

Here is a SQL (the standard language for asking a database for data) sketch for the rate metric.

```sql
SELECT
  r.region_id,
  r.region_name,
  COUNT(o.order_id) AS orders,
  h.households,
  COUNT(o.order_id) * 1000.0 / NULLIF(h.households, 0) AS orders_per_1k_hh
FROM regions r
LEFT JOIN households h ON h.region_id = r.region_id
LEFT JOIN orders o
  ON o.region_id = r.region_id
 AND o.order_date BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
GROUP BY r.region_id, r.region_name, h.households;
```

Then apply a minimum volume rule before you celebrate a region with a high rate.

```sql
SELECT *
FROM region_rates
WHERE orders >= 100  -- suppress fluky high rates on tiny volume
ORDER BY orders_per_1k_hh DESC;
```

West, with 1,200 orders, might still qualify. A region with 12 orders and a wild rate should not lead a meeting about where to invest.

---

Full explanation: [How to make data maps that inform without misleading people](https://analyticsmadesimple.com/tutorials/maps-that-inform-without-misleading/)
