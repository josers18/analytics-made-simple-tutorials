-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to read a business number in context before you react to it (https://analyticsmadesimple.com/tutorials/reading-a-number-like-an-adult/)
-- License: MIT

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
