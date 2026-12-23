# How a data catalog settles which copy of your company's data is correct

> Companion code for [How a data catalog settles which copy of your company's data is correct](https://analyticsmadesimple.com/tutorials/catalogs-and-where-is-the-truth/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A mini catalog for the orders domain

Here are sample "do not use" rules worth putting on the certified card:

```sql
-- Example guardrail comment in a BI-facing view
-- Certified grain: one row per order_id x week_end_date
-- Do NOT join to raw.checkout_orders for board metrics
-- Do NOT filter week_end_date = CURRENT_DATE for "final" weekly revenue
-- Definition: wiki/metrics/weekly-net-revenue
CREATE VIEW analytics.certified.v_weekly_order_facts AS
SELECT *
FROM analytics.certified.weekly_order_facts;
```

This creates a view, a saved query people can use like a table, over the certified weekly table. The comment lines at the top are the rules readers see first: what one row means, which table not to join, which filter not to use for final numbers, and where the definition lives.

---

Full explanation: [How a data catalog settles which copy of your company's data is correct](https://analyticsmadesimple.com/tutorials/catalogs-and-where-is-the-truth/)
