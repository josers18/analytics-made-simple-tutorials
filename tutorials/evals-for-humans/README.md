# How to check an AI tool's answers yourself before you trust it at work

> Companion code for [How to check an AI tool's answers yourself before you trust it at work](https://analyticsmadesimple.com/tutorials/evals-for-humans/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: one golden card in the wild

**Reference sketch you keep private (or in the eval sheet, but not in the model prompt every time):**

```sql
SELECT
  DATE_TRUNC('week', order_date) AS fiscal_week_start, -- confirm Sunday
  shipping_country,
  SUM(o.gross_amount) - COALESCE(SUM(r.refund_amount), 0) AS net_revenue
FROM orders o
LEFT JOIN refunds r
  ON o.order_id = r.order_id
 AND r.refund_status = 'completed'
WHERE o.status <> 'cancelled'
  AND o.order_date >= DATE '2025-01-01'
  AND o.order_date < DATE '2026-01-01'
GROUP BY 1, 2
ORDER BY 1, 2;
```

Your week-start function may differ by warehouse. The point of the reference is a known good shape, not copy-paste religion. When you score a model's answer, check five things.

Output shown in the post:

```text
date | model_or_prompt_version | case_id | pass_fail | axes_failed | notes
2026-07-23 | vendor-x-default | G1-revenue | fail | schema, time | used sales_region; week Mon start
```

---

Full explanation: [How to check an AI tool's answers yourself before you trust it at work](https://analyticsmadesimple.com/tutorials/evals-for-humans/)
