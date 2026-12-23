# How to write a one-page analytics brief

> Companion code for [How to write a one-page analytics brief](https://analyticsmadesimple.com/tutorials/how-to-write-a-one-page-analytics-brief/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## From brief to first query without losing the plot

Once the page is full, your first technical moves should be boring on purpose. Confirm the table and grain exist, or note that they do not. Write the exclusion filters as comments in SQL or as a checklist in the notebook. Produce only the success shape you agreed on, whether that is a ranking, a trend, or a before/after, instead of twelve extra tabs nobody asked for. Attach the brief to the deliverable so the room cannot forget the decision it was supposed to support.

```sql
-- Brief: after-hours ticket share, last 12 complete weeks
-- Grain: one support ticket
-- Decision: night-shift coverage yes/no (owner: Head of Support)
-- Exclusions: spam, internal test accounts
SELECT
  DATE_TRUNC('week', created_at) AS week_start,
  COUNT(*) FILTER (WHERE EXTRACT(HOUR FROM created_at) >= 20) AS after_hours,
  COUNT(*) AS all_tickets,
  ROUND(
    100.0 * COUNT(*) FILTER (WHERE EXTRACT(HOUR FROM created_at) >= 20)
      / NULLIF(COUNT(*), 0),
    1
  ) AS after_hours_pct
FROM support.tickets
WHERE created_at >= CURRENT_DATE - INTERVAL '12 weeks'
  AND is_spam = false
  AND is_internal_test = false
GROUP BY 1
ORDER BY 1;
```

This query counts, for each week, the support tickets created at 8 p.m. or later, all tickets, and the after-hours share as a percentage. The comment lines on top repeat the brief, so anyone reading the query knows the question, the rules, and who decides.

---

Full explanation: [How to write a one-page analytics brief](https://analyticsmadesimple.com/tutorials/how-to-write-a-one-page-analytics-brief/)
