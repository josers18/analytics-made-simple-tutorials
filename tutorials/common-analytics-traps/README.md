# Common analytics traps

> Companion code for [Common analytics traps](https://analyticsmadesimple.com/tutorials/common-analytics-traps/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## 4. Wrong grain

**Workplace version:** A join to a marketing attribution table multiplies each order by the number of touchpoints it had. Suddenly "orders" are up threefold and nobody actually changed the product.

```sql
-- Smell test: if a join multiplies rows, aggregates can lie.
-- Count distinct keys before and after the join.
SELECT
  COUNT(*) AS row_count,
  COUNT(DISTINCT order_id) AS orders,
  SUM(amount) AS revenue_sum
FROM analytics.orders_joined_touches;
```

If `row_count` is much larger than `orders`, you are one careless `SUM` away from fiction, so fix the grain before you fix the slide title.

---

Full explanation: [Common analytics traps](https://analyticsmadesimple.com/tutorials/common-analytics-traps/)
