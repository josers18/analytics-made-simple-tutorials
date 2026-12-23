# How to build a customer funnel that matches how your product delivers value

> Companion code for [How to build a customer funnel that matches how your product delivers value](https://analyticsmadesimple.com/tutorials/funnel-stages-that-match-the-product/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: notes app software

The product team reads this and does not just say "fix the top of the funnel." A 55% move from signup to activation may be healthy, while payment at 8.2% of activated users may be the real monetization problem. Or the sales cycle may be long, so payment needs a 30-day window instead of 7. That is why the funnel card must include a window for each step, and not one global magic window.

```sql
-- Sketch: signup to activate within 7 days
-- Grain: one row per user who signed up in the cohort week
SELECT
  u.user_id,
  u.account_created_at,
  MIN(e.event_at) AS first_value_at,
  CASE
    WHEN MIN(e.event_at) <= u.account_created_at + INTERVAL '7' DAY
    THEN 1 ELSE 0
  END AS activated_7d
FROM users u
LEFT JOIN events e
  ON e.user_id = u.user_id
 AND e.event_name IN ('note_created', 'teammate_invited')
 -- note_created also filtered by length in upstream model
GROUP BY 1, 2;
```

For each user, the query finds the first time they did one of the two value events and marks them activated (1) if that happened within 7 days of signing up. The left join keeps users who never did either, so they count as not activated instead of quietly dropping out of the funnel.

---

Full explanation: [How to build a customer funnel that matches how your product delivers value](https://analyticsmadesimple.com/tutorials/funnel-stages-that-match-the-product/)
