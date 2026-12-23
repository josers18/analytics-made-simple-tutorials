-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to write a one-page definition for every business metric people argue about (https://analyticsmadesimple.com/tutorials/definitions-and-metric-specs/)
-- License: MIT

SELECT
  date_trunc('week', e.occurred_at AT TIME ZONE 'America/New_York')::date
    AS week_start_ny,
  COUNT(DISTINCT a.account_id) AS waa
FROM billing.accounts AS a
JOIN map.account_to_tenant AS m
  ON m.account_id = a.account_id
JOIN product.events AS e
  ON e.tenant_id = m.tenant_id
WHERE a.status = 'paid'
  AND a.is_internal = FALSE
  AND a.is_test = FALSE
  AND e.event_name IN ('report_export', 'dashboard_share', 'api_write')
  AND e.is_staff_impersonation = FALSE
  AND e.occurred_at >= DATE '2026-03-01'  -- post instrumentation fix
GROUP BY 1
ORDER BY 1;
