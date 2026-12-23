# How data teams can work with Legal and Security instead of fearing them

> Companion code for [How data teams can work with Legal and Security instead of fearing them](https://analyticsmadesimple.com/tutorials/working-with-legal-security-without-panic/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Redaction checklist before you share

Here is a SQL (the standard language for asking a database for data) sketch of a minimized support extract, as an example only:

```sql
-- Example minimized extract: no direct contact fields
SELECT
  MD5(CAST(ticket_id AS VARCHAR) || :pepper) AS ticket_token,
  product_area,
  theme_tag,
  DATE_TRUNC('week', created_at) AS week_start,
  CASE
    WHEN LENGTH(body) < 200 THEN 'short'
    WHEN LENGTH(body) < 1000 THEN 'medium'
    ELSE 'long'
  END AS body_len_bucket
  -- intentionally no email, phone, or raw body
FROM support.tickets
WHERE created_at >= CURRENT_DATE - INTERVAL '90' DAY
  AND COALESCE(sensitivity_tag, '') NOT IN ('legal', 'hr', 'security')
ORDER BY random()
LIMIT 5000;
```

If the vendor truly needs free text, that is a design problem. Solve it with Security and Legal. Do not just add the column back. Bring the intake card.

---

Full explanation: [How data teams can work with Legal and Security instead of fearing them](https://analyticsmadesimple.com/tutorials/working-with-legal-security-without-panic/)
