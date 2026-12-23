-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to build a customer funnel that matches how your product delivers value (https://analyticsmadesimple.com/tutorials/funnel-stages-that-match-the-product/)
-- License: MIT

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
