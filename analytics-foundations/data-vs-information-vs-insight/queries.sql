-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: What is the difference between data, information, and insight? (https://analyticsmadesimple.com/tutorials/data-vs-information-vs-insight/)
-- License: MIT

-- Made-up practice data: one row per support ticket
CREATE TABLE support_tickets AS
SELECT * FROM (VALUES
  (TIMESTAMP '2026-09-02 09:15', 'billing', 3.0, FALSE),
  (TIMESTAMP '2026-09-03 14:40', 'login',   1.5, FALSE),
  (TIMESTAMP '2026-09-04 21:10', 'login',   9.0, FALSE),
  (TIMESTAMP '2026-09-05 23:30', 'billing', 12.0, FALSE),
  (TIMESTAMP '2026-09-06 02:05', 'login',   7.5, FALSE),
  (TIMESTAMP '2026-09-08 11:00', 'billing', 2.5, FALSE),
  (TIMESTAMP '2026-09-09 22:45', 'spam',    0.1, TRUE)
) AS t(created_at, category, resolve_hours, is_spam);

-- Information: ticket counts and average hours to resolve, by time of day and category
SELECT
  CASE
    WHEN EXTRACT(HOUR FROM created_at) >= 20
      OR EXTRACT(HOUR FROM created_at) < 8
    THEN 'after_hours'
    ELSE 'business_hours'
  END AS daypart,
  category,
  COUNT(*) AS tickets,
  ROUND(AVG(resolve_hours), 1) AS avg_resolve_hours
FROM support_tickets
WHERE created_at >= DATE '2026-09-01'
  AND is_spam = FALSE
GROUP BY 1, 2
ORDER BY 1, 2;
