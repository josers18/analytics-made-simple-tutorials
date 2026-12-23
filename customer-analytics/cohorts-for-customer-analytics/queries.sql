-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: Cohort analysis: how to tell whether customers stick around (https://analyticsmadesimple.com/tutorials/cohorts-for-customer-analytics/)
-- License: MIT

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
