# Sampling and bias for analysts

> Companion code for [Sampling and bias for analysts](https://analyticsmadesimple.com/tutorials/sampling-and-bias-for-analysts/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A short SQL pattern for documenting the funnel into the sample

You do not need fancy statistics software to start. Count how many people passed through each step that created the sample, and keep those counts next to the metric.

```sql
WITH base AS (
  SELECT user_id, account_id, plan_tier
  FROM users
  WHERE last_login_at >= CURRENT_DATE - INTERVAL '90' DAY
),
prompted AS (
  SELECT DISTINCT user_id
  FROM survey_impressions
  WHERE survey_id = 'nps_inapp_v3'
    AND impressed_at >= CURRENT_DATE - INTERVAL '90' DAY
),
answered AS (
  SELECT user_id, nps_score, submitted_at
  FROM survey_responses
  WHERE survey_id = 'nps_inapp_v3'
    AND submitted_at >= CURRENT_DATE - INTERVAL '90' DAY
)
SELECT
  (SELECT COUNT(*) FROM base) AS logged_in_users,
  (SELECT COUNT(*) FROM prompted) AS saw_prompt,
  (SELECT COUNT(*) FROM answered) AS responded,
  ROUND(100.0 * (SELECT COUNT(*) FROM answered)
    / NULLIF((SELECT COUNT(*) FROM prompted), 0), 1) AS response_rate_pct
;
```

Put those four numbers in the slide footer, since people argue less with a footer that shows the arithmetic.

---

Full explanation: [Sampling and bias for analysts](https://analyticsmadesimple.com/tutorials/sampling-and-bias-for-analysts/)
