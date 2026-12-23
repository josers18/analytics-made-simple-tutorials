# What is data grain? Why you must know what one row in a table means

> Companion code for [What is data grain? Why you must know what one row in a table means](https://analyticsmadesimple.com/tutorials/what-is-grain-in-data/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: three revenues from one shop

Correct order-level revenue for customer C7 is 100, and correct line-level product revenue for the mug is 50. Here is the classic mistake, which is to join headers to lines and then sum the header total.

```sql
SELECT
  o.customer_id,
  SUM(o.order_total) AS wrong_revenue
FROM orders o
JOIN order_lines l
  ON o.order_id = l.order_id
GROUP BY o.customer_id;
```

For C7, order 1001 appears twice because it has two lines, so 80 is counted twice, plus 20 once, for a "revenue" of 180. The shop did not earn 180. The join changed the grain under the sum.

These safer patterns work, and you should pick one and stick to it:

```sql
-- Stay at order grain: no line join needed for total revenue
SELECT
  customer_id,
  SUM(order_total) AS revenue
FROM orders
GROUP BY customer_id;

-- Or: build revenue from lines only (line grain, additive amounts)
SELECT
  o.customer_id,
  SUM(l.line_amount) AS revenue
FROM orders o
JOIN order_lines l
  ON o.order_id = l.order_id
GROUP BY o.customer_id;
```

Both correct paths return 100 for C7. They agree because the line amounts sum to the header totals in this toy set. In real systems, discounts, tax, shipping, and partial refunds break that equality. Then you must declare which grain and which amount column is the source of truth for "revenue."

---

Full explanation: [What is data grain? Why you must know what one row in a table means](https://analyticsmadesimple.com/tutorials/what-is-grain-in-data/)
