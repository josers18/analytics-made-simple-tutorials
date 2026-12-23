# What is the difference between data, information, and insight?

> Companion code for [What is the difference between data, information, and insight?](https://analyticsmadesimple.com/tutorials/data-vs-information-vs-insight/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Optional SQL: from rows to information

You do not need SQL to understand the ladder. When you implement, SQL (the language used to ask databases for data) is a common way to turn data into information. The example below makes a small table of made-up support tickets, then counts them by time of day and topic:

```sql
-- Made-up practice data: one row per support ticket
CREATE TABLE support_tickets AS
SELECT * FROM (VALUES
  (TIMESTAMP '2026-09-02 09:15', 'billing', 3.0, FALSE),
  (TIMESTAMP '2026-09-03 14:40', 'login',   1.5, FALSE),
  (TIMESTAMP '2026-09-04 21:10', 'login',   9.0, FALSE),
  (TIMESTAMP '2026-09-05 23:30', 'billing', 12.0, FALSE),
  (TIMESTAMP '2026-09-06 02:05', 'login',   7.5, FALSE),
  (TIMESTAMP '2026-09-08 11:00', 'billing', 2.5, FALSE),
  (TIMESTAMP '2026-09-09 22:45', 'spam',    0.1, TRUE)
) AS t(created_at, category, resolve_hours, is_spam);

-- Information: ticket counts and average hours to resolve, by time of day and category
SELECT
  CASE
    WHEN EXTRACT(HOUR FROM created_at) >= 20
      OR EXTRACT(HOUR FROM created_at) < 8
    THEN 'after_hours'
    ELSE 'business_hours'
  END AS daypart,
  category,
  COUNT(*) AS tickets,
  ROUND(AVG(resolve_hours), 1) AS avg_resolve_hours
FROM support_tickets
WHERE created_at >= DATE '2026-09-01'
  AND is_spam = FALSE
GROUP BY 1, 2
ORDER BY 1, 2;
```

Running it in DuckDB (a free database that runs on your own computer) prints:

Output shown in the post:

```text
daypart        | category | tickets | avg_resolve_hours
after_hours    | billing  |       1 |              12.0
after_hours    | login    |       2 |               8.3
business_hours | billing  |       2 |               2.8
business_hours | login    |       1 |               1.5
```

---

Full explanation: [What is the difference between data, information, and insight?](https://analyticsmadesimple.com/tutorials/data-vs-information-vs-insight/)
