-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: Inclusive metrics: how to spot the people your numbers leave out (https://analyticsmadesimple.com/tutorials/inclusive-metrics-whose-story-is-missing/)
-- License: MIT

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
