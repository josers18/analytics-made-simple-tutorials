-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How data teams can work with Legal and Security instead of fearing them (https://analyticsmadesimple.com/tutorials/working-with-legal-security-without-panic/)
-- License: MIT

-- Example minimized extract: no direct contact fields
SELECT
  MD5(CAST(ticket_id AS VARCHAR) || :pepper) AS ticket_token,
  product_area,
  theme_tag,
  DATE_TRUNC('week', created_at) AS week_start,
  CASE
    WHEN LENGTH(body) < 200 THEN 'short'
    WHEN LENGTH(body) < 1000 THEN 'medium'
    ELSE 'long'
  END AS body_len_bucket
  -- intentionally no email, phone, or raw body
FROM support.tickets
WHERE created_at >= CURRENT_DATE - INTERVAL '90' DAY
  AND COALESCE(sensitivity_tag, '') NOT IN ('legal', 'hr', 'security')
ORDER BY random()
LIMIT 5000;
