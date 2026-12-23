# How to use AI to write data documentation and data dictionaries

> Companion code for [How to use AI to write data documentation and data dictionaries](https://analyticsmadesimple.com/tutorials/ai-for-documentation-and-data-dictionaries/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A worked example: the weekly_order_facts card

You feed the model the column-list prompt above (each column's name and type), and it returns polished YAML, a simple text format for structured notes. Then you verify it with this query:

```sql
-- Grain check: should be unique on order_id + week_end_date
SELECT order_id, week_end_date, COUNT(*) AS n
FROM analytics.certified.weekly_order_facts
WHERE week_end_date BETWEEN DATE '2026-02-01' AND DATE '2026-02-28'
GROUP BY 1, 2
HAVING COUNT(*) > 1
LIMIT 20;

-- Enum check
SELECT status, COUNT(*) AS n
FROM analytics.certified.weekly_order_facts
WHERE week_end_date = DATE '2026-02-28'
GROUP BY 1
ORDER BY n DESC;

-- Finance reconcile sketch (toy window)
SELECT
  ROUND(SUM(CASE WHEN status = 'paid' THEN amount
                 WHEN status = 'refunded' THEN amount
                 ELSE 0 END), 2) AS net_amount
FROM analytics.certified.weekly_order_facts
WHERE week_end_date = DATE '2026-02-28';
```

These three queries check what the AI wrote about the table. The first lists any order that appears twice in the same week, the second counts each status value so you can spot one the description missed, and the third adds up net revenue so you can compare it with Finance's figure.

---

Full explanation: [How to use AI to write data documentation and data dictionaries](https://analyticsmadesimple.com/tutorials/ai-for-documentation-and-data-dictionaries/)
