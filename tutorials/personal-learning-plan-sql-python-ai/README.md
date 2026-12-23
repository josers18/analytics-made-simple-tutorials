# Building a personal learning plan: SQL to Python to AI

> Companion code for [Building a personal learning plan: SQL to Python to AI](https://analyticsmadesimple.com/tutorials/personal-learning-plan-sql-python-ai/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A worked example: an eight-hour week

Your mid-plan SQL proof for repeat purchases might start like this. It uses a toy schema (the layout of tables and columns), so focus on the structure.

```sql
WITH order_facts AS (
  SELECT
    o.order_id,
    o.customer_id,
    DATE_TRUNC('week', o.order_ts) AS order_week,
    o.order_amount
  FROM orders o
  WHERE o.status = 'completed'
),
customer_weeks AS (
  SELECT
    customer_id,
    order_week,
    SUM(order_amount) AS revenue,
    COUNT(*) AS orders
  FROM order_facts
  GROUP BY 1, 2
)
SELECT
  order_week,
  COUNT(DISTINCT customer_id) AS active_customers,
  SUM(revenue) AS weekly_revenue,
  SUM(CASE WHEN orders >= 2 THEN 1 ELSE 0 END) AS multi_order_customers
FROM customer_weeks
GROUP BY 1
ORDER BY 1;
```

This query works in three steps: it picks completed orders and tags each with its week, totals each customer's orders and revenue per week, and then counts, for each week, the active customers, the revenue, and the customers who ordered at least twice. The last number is the repeat-purchase signal the plan is about.

---

Full explanation: [Building a personal learning plan: SQL to Python to AI](https://analyticsmadesimple.com/tutorials/personal-learning-plan-sql-python-ai/)
