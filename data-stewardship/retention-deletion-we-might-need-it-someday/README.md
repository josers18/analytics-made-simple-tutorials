# How to set data retention rules so you stop keeping data you don't need

> Companion code for [How to set data retention rules so you stop keeping data you don't need](https://analyticsmadesimple.com/tutorials/retention-deletion-we-might-need-it-someday/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: the "temporary" support export

The next block is an inventory sketch for the warehouse side. The names are toy names, so adapt them to your own catalog.

```sql
-- Find aged support extracts staged for "temporary" analysis
-- Example only: replace schema/table names with your inventory

SELECT
  table_schema,
  table_name,
  created_at,
  last_queried_at,
  row_count,
  has_email_column,
  has_phone_column
FROM stewardship.dataset_inventory
WHERE domain = 'support'
  AND purpose_tag IN ('ad_hoc_export', 'sandbox', 'vendor_poc')
  AND created_at < CURRENT_DATE - INTERVAL '30' DAY
ORDER BY created_at;

-- Age profile of a hot table that should roll off
SELECT
  DATE_TRUNC('month', created_at) AS ticket_month,
  COUNT(*) AS tickets,
  COUNT(DISTINCT customer_email) AS distinct_emails
FROM support.tickets_raw
GROUP BY 1
ORDER BY 1;

-- Example deletion of a staged extract past its clock
-- Run only with approval, backups policy understood, and no legal hold
-- BEGIN;
-- DELETE FROM analytics_staging.support_export_2025_q4
-- WHERE export_batch_id = 'tmp-2025-11-02';
-- COMMIT;
```

The first query lists support data copies made for temporary analysis that are more than 30 days old, along with when they were last used and whether they hold emails or phone numbers. The second counts tickets and customers by month in a table that should be trimmed, so you can see how much old data it still keeps.

For free-text themes, prefer aggregate outputs early.

```sql
-- Keep what leadership needs without retaining customer contact fields
CREATE TABLE analytics.support_theme_monthly AS
SELECT
  DATE_TRUNC('month', created_at) AS month,
  product_area,
  theme_tag,
  COUNT(*) AS ticket_count
FROM support.tickets_tagged
WHERE created_at >= DATE '2024-01-01'
GROUP BY 1, 2, 3;
```

This creates a new summary table that keeps only the month, product area, theme, and ticket count. Leadership still gets the trends, but the customer contact details are left behind, so the detailed copy can be deleted on schedule.

---

Full explanation: [How to set data retention rules so you stop keeping data you don't need](https://analyticsmadesimple.com/tutorials/retention-deletion-we-might-need-it-someday/)
