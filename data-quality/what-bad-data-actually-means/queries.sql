-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: What does bad data mean? How to name the problem so you can fix it (https://analyticsmadesimple.com/tutorials/what-bad-data-actually-means/)
-- License: MIT

SELECT
  COUNT(*) AS row_count,
  COUNT(DISTINCT ticket_id) AS distinct_tickets,
  COUNT(*) - COUNT(customer_email) AS missing_email,
  COUNT(*) FILTER (WHERE status ILIKE 'closed' AND closed_at IS NULL) AS closed_without_time,
  COUNT(*) FILTER (WHERE status ILIKE 'open' AND closed_at IS NOT NULL) AS open_with_close_time
FROM tickets_raw;
