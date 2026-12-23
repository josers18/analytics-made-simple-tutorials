# How to Check AI-Written SQL Before You Ship It

> Companion code for [How to Check AI-Written SQL Before You Ship It](https://analyticsmadesimple.com/tutorials/how-to-check-ai-written-sql/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## 1. Confirm the grain

AI often returns order-level rows when you needed one row per customer per day. Compare these two patterns:

```sql
-- Risky: looks like "daily revenue" but is still order grain
SELECT
  order_date,
  customer_id,
  SUM(amount) AS revenue
FROM orders
GROUP BY order_date, customer_id;
```

```sql
-- Clear daily grain: one row per day
SELECT
  order_date,
  SUM(amount) AS revenue,
  COUNT(DISTINCT customer_id) AS customers
FROM orders
GROUP BY order_date
ORDER BY order_date;
```

Before you ship a query (a written request for data), say its grain, meaning what one row stands for, out loud: “This query returns one row per ___.” If you can’t finish that sentence, rewrite.

## 2. Check joins and filters

A confident INNER JOIN can drop rows you still need. Prefer LEFT JOIN when the right-side table is optional, and always pin the tenant and date window:

```sql
-- Common AI slip: INNER JOIN drops customers with no orders
SELECT c.customer_id, c.name, SUM(o.amount) AS lifetime_value
FROM customers c
INNER JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_date >= '2024-01-01'
GROUP BY c.customer_id, c.name;
```

```sql
-- Safer: keep customers, filter dates on the join, scope tenant
SELECT
  c.customer_id,
  c.name,
  COALESCE(SUM(o.amount), 0) AS lifetime_value
FROM customers c
LEFT JOIN orders o
  ON o.customer_id = c.customer_id
 AND o.order_date >= DATE '2024-01-01'
 AND o.order_date <  DATE '2025-01-01'
WHERE c.tenant_id = :tenant_id
GROUP BY c.customer_id, c.name;
```

Also scan for invented columns (`o.revenue` when the column is `amount`) and missing predicates on multi-tenant tables.

## 3. Run it small, then compare

Start with a tight window and a row limit while you validate:

```sql
-- Draft check: one day + hard limit
SELECT
  order_id,
  customer_id,
  amount,
  order_date
FROM orders
WHERE order_date = DATE '2024-06-15'
  AND tenant_id = :tenant_id
ORDER BY order_id
LIMIT 100;
```

Then reconcile totals against a trusted source (warehouse metric, last week’s export, or a known dashboard):

```sql
-- Spot-check aggregate for the same day
SELECT
  COUNT(*) AS order_count,
  COUNT(DISTINCT customer_id) AS customers,
  ROUND(SUM(amount), 2) AS revenue
FROM orders
WHERE order_date = DATE '2024-06-15'
  AND tenant_id = :tenant_id;
```

This query counts orders, distinct customers, and total revenue for one day and one customer account. Compare the three numbers with a trusted source for that day; if they match, the query's filters are probably right.

---

Full explanation: [How to Check AI-Written SQL Before You Ship It](https://analyticsmadesimple.com/tutorials/how-to-check-ai-written-sql/)
