# How to read a business number in context before you react to it

> Companion code for [How to read a business number in context before you react to it](https://analyticsmadesimple.com/tutorials/reading-a-number-like-an-adult/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A small SQL pattern for count + rate together

When you build a weekly report from a database, return the ingredients and not only the finished rate, so that whoever reads it later can check your work. The query below (written in SQL, the standard language for asking databases questions) counts visits and signups per week and then divides one by the other.

```sql
SELECT
  DATE_TRUNC('week', event_date) AS week_start,
  COUNT(*) FILTER (WHERE event_type = 'signup') AS signups,
  COUNT(*) FILTER (WHERE event_type = 'visit') AS visits,
  ROUND(
    100.0 * COUNT(*) FILTER (WHERE event_type = 'signup')
      / NULLIF(COUNT(*) FILTER (WHERE event_type = 'visit'), 0),
    2
  ) AS signup_rate_pct
FROM analytics.web_events
WHERE event_date >= CURRENT_DATE - INTERVAL '90 days'
  AND event_type IN ('visit', 'signup')
GROUP BY 1
ORDER BY 1;
```

You can chart signups and the rate on two axes or side by side. What matters most is that the rate never travels without the base sizes sitting next to it.

---

Full explanation: [How to read a business number in context before you react to it](https://analyticsmadesimple.com/tutorials/reading-a-number-like-an-adult/)
