-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to write a one-page analytics brief (https://analyticsmadesimple.com/tutorials/how-to-write-a-one-page-analytics-brief/)
-- License: MIT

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
