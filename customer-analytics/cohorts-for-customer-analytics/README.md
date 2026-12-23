# Cohort analysis: how to tell whether customers stick around

> Companion code for [Cohort analysis: how to tell whether customers stick around](https://analyticsmadesimple.com/tutorials/cohorts-for-customer-analytics/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: signup cohorts for a notes app

For toy numbers, the January week cohort has N = 2,000 users, and the February week cohort has N = 2,200. The activity counts produce the percentages in the grid above. January week 4 has 800 active users, which is 40%, and February week 4 has 968, which is 44%.

```sql
-- Weekly signup cohort retention sketch
-- age_week 0 = week of signup; 1 = next week, etc.

WITH signups AS (
  SELECT
    user_id,
    date_trunc('week', account_created_at) AS cohort_week,
    account_created_at
  FROM analytics.user_signups
  WHERE is_employee = FALSE
),
activity AS (
  SELECT
    user_id,
    date_trunc('week', event_at) AS activity_week
  FROM analytics.events
  WHERE event_name IN ('note_created', 'note_edited')
  GROUP BY 1, 2
),
aged AS (
  SELECT
    s.cohort_week,
    s.user_id,
    CAST(
      date_diff('week', s.cohort_week, a.activity_week)
      AS INTEGER
    ) AS age_week
  FROM signups s
  JOIN activity a ON a.user_id = s.user_id
  WHERE a.activity_week >= s.cohort_week
)
SELECT
  cohort_week,
  age_week,
  COUNT(DISTINCT user_id) * 1.0
    / MAX(cohort_size) AS retention_rate
FROM aged
JOIN (
  SELECT cohort_week, COUNT(*) AS cohort_size
  FROM signups
  GROUP BY 1
) c USING (cohort_week)
WHERE age_week IN (0, 1, 4, 8)
GROUP BY 1, 2
ORDER BY 1, 2;
```

The exact date functions differ between BigQuery, Snowflake, and DuckDB, but the logic is the same. You need a starting bucket, an age counted in periods, and a count of distinct active users divided by the original size. When an AI assistant writes this SQL (the standard language for asking a database questions), check the age calculation and how it treats immature cohorts. The post on [how to check AI-written SQL](https://analyticsmadesimple.com/tutorials/how-to-check-ai-written-sql/) shows how.

---

Full explanation: [Cohort analysis: how to tell whether customers stick around](https://analyticsmadesimple.com/tutorials/cohorts-for-customer-analytics/)
