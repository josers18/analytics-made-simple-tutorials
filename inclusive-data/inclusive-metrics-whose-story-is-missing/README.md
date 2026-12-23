# Inclusive metrics: how to spot the people your numbers leave out

> Companion code for [Inclusive metrics: how to spot the people your numbers leave out](https://analyticsmadesimple.com/tutorials/inclusive-metrics-whose-story-is-missing/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: activation rate and the people who never count

A small SQL sketch, with toy names, shows how easy it is to hide people inside a WHERE clause (the part of a query that filters rows) that looks professional.

```sql
-- Steering metric as currently defined
SELECT
  DATE_TRUNC('week', u.signed_up_at) AS signup_week,
  COUNT(*) FILTER (
    WHERE u.photo_uploaded_at IS NOT NULL
      AND u.first_project_at <= u.signed_up_at + INTERVAL '7 days'
  )::float / NULLIF(COUNT(*), 0) AS activation_rate
FROM users u
WHERE u.account_status = 'active'
  AND u.signup_surface = 'main_app'  -- partner embed excluded
  AND u.locale IN ('en-US', 'en-GB') -- "for now"
GROUP BY 1
ORDER BY 1;
```

The filters may be temporary, but temporary filters have a habit of becoming "how we measure success." The inclusive habit is to write those filters on the metric card in everyday language and to schedule a date when you will revisit them.

---

Full explanation: [Inclusive metrics: how to spot the people your numbers leave out](https://analyticsmadesimple.com/tutorials/inclusive-metrics-whose-story-is-missing/)
