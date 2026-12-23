-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to start a data analysis: agree on the business decision first (https://analyticsmadesimple.com/tutorials/what-problem-are-we-actually-solving/)
-- License: MIT

-- Question: is after-hours ticket share rising?
-- Grain: one row per ticket
-- Window: last 12 complete weeks
SELECT
  DATE_TRUNC('week', created_at) AS week_start,
  COUNT(*) AS tickets,
  COUNT(*) FILTER (
    WHERE EXTRACT(HOUR FROM created_at) >= 20
       OR EXTRACT(HOUR FROM created_at) < 8
  ) AS after_hours_tickets
FROM support_tickets
WHERE created_at >= CURRENT_DATE - INTERVAL '12 weeks'
  AND is_spam = FALSE
  AND is_test = FALSE
GROUP BY 1
ORDER BY 1;
