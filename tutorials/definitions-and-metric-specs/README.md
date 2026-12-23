# How to write a one-page definition for every business metric people argue about

> Companion code for [How to write a one-page definition for every business metric people argue about](https://analyticsmadesimple.com/tutorials/definitions-and-metric-specs/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## SQL sketch (documentation, not production gospel)

**Caveats:** Mobile app events were under-tracked before March, so do not compare earlier WAA to current values without a break note. API write calls can be scripted, so watch accounts with extreme API-only activity. WAA is not revenue and is not seat utilization.

```sql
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
```

Real production may use dbt models, incremental tables, or a semantic layer, which is a shared place where metric definitions live. The sketch still earns its place because it forces the event names, joins, and exclusions into the open.

---

Full explanation: [How to write a one-page definition for every business metric people argue about](https://analyticsmadesimple.com/tutorials/definitions-and-metric-specs/)
