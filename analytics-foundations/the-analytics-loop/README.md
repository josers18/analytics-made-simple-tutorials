# How to make sure every data analysis leads to a business decision

> Companion code for [How to make sure every data analysis leads to a business decision](https://analyticsmadesimple.com/tutorials/the-analytics-loop/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Step 3: Transform

Here is a sketch that builds weekly late rate by warehouse for ground packages. Comments map back to the brief.

```sql
-- Question: late ground packages by warehouse (last 8 complete weeks)
-- Grain: one row per package
-- Definition: late if delivery_date > ship_date + 2 days
SELECT
  warehouse_code,
  DATE_TRUNC('week', ship_date) AS week_start,
  COUNT(*) AS packages,
  COUNT(*) FILTER (
    WHERE delivery_date IS NOT NULL
      AND delivery_date > ship_date + INTERVAL '2 days'
  ) AS late_packages,
  ROUND(
    100.0 * COUNT(*) FILTER (
      WHERE delivery_date IS NOT NULL
        AND delivery_date > ship_date + INTERVAL '2 days'
    ) / NULLIF(COUNT(*), 0),
    1
  ) AS late_rate_pct
FROM shipments
WHERE service_level = 'ground'
  AND is_test = FALSE
  AND is_cancelled = FALSE
  AND ship_date >= CURRENT_DATE - INTERVAL '8 weeks'
  AND ship_date < DATE_TRUNC('week', CURRENT_DATE)
GROUP BY 1, 2
ORDER BY 1, 2;
```

That output is still **information**, not a decision. You have rates by warehouse and week. You have not yet said what Ops should do. For AI-written SQL, run the same checklist you use on human SQL: grain, filters, join type, sample totals (see [How to Check AI-Written SQL Before You Ship It](https://analyticsmadesimple.com/tutorials/how-to-check-ai-written-sql/)).

---

Full explanation: [How to make sure every data analysis leads to a business decision](https://analyticsmadesimple.com/tutorials/the-analytics-loop/)
