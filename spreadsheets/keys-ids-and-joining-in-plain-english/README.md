# Keys, IDs, and joining in plain English

> Companion code for [Keys, IDs, and joining in plain English](https://analyticsmadesimple.com/tutorials/keys-ids-and-joining-in-plain-english/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## How SQL will feel later

SQL is the language most databases use to ask questions of tables, and its joins follow the same idea with stricter grammar. If you already think in keys, the join lessons in the [SQL series](https://analyticsmadesimple.com/series/sql/) will click faster. If you think in names, SQL will feel as if the computer is being picky. It is protecting you from the mismatch you would otherwise find in a board deck.

```sql
SELECT c.name, o.order_id, o.amount
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id;
```

Read it as: start from customers, then attach each order where the two customer IDs are equal.

---

Full explanation: [Keys, IDs, and joining in plain English](https://analyticsmadesimple.com/tutorials/keys-ids-and-joining-in-plain-english/)
