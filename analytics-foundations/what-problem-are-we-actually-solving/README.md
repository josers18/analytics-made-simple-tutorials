# How to start a data analysis: agree on the business decision first

> Companion code for [How to start a data analysis: agree on the business decision first](https://analyticsmadesimple.com/tutorials/what-problem-are-we-actually-solving/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## From brief to first query (optional SQL sketch)

You do not need SQL to frame a problem. When you do write SQL later, the brief becomes a checklist for the query instead of a blank page. Example sketch for the support scenario, not production-perfect, but directed:

```sql
-- Question: is after-hours ticket share rising?
-- Grain: one row per ticket
-- Window: last 12 complete weeks
SELECT
  DATE_TRUNC('week', created_at) AS week_start,
  COUNT(*) AS tickets,
  COUNT(*) FILTER (
    WHERE EXTRACT(HOUR FROM created_at) >= 20
       OR EXTRACT(HOUR FROM created_at) < 8
  ) AS after_hours_tickets
FROM support_tickets
WHERE created_at >= CURRENT_DATE - INTERVAL '12 weeks'
  AND is_spam = FALSE
  AND is_test = FALSE
GROUP BY 1
ORDER BY 1;
```

This query counts tickets per week for the last 12 weeks, and separately counts the ones created between 8 p.m. and 8 a.m., leaving out spam and test tickets. The comment lines at the top carry the question, what one row means, and the time window, so the query and the brief stay together.

---

Full explanation: [How to start a data analysis: agree on the business decision first](https://analyticsmadesimple.com/tutorials/what-problem-are-we-actually-solving/)
