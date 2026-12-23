# How to document data quality so other teams trust your tables

> Companion code for [How to document data quality so other teams trust your tables](https://analyticsmadesimple.com/tutorials/documenting-quality-so-others-trust-you/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Optional: a one-query status face for SQL users

You can store the same content as Markdown (plain text with simple marks for headings), a config file, a warehouse table, or a wiki page. The format matters less than the fields and the honesty.

```sql
-- Latest scorecard face for BI description or a status tile
SELECT
  dataset_name,
  owner_primary,
  grain,
  overall_status,
  failing_checks,
  known_issues_open,
  last_green_at_utc,
  next_human_review_at
FROM analytics.dq_scorecard_current
WHERE dataset_name = 'orders_fact';

-- overall_status example logic (materialize in your job)
-- FAIL if any gate check failed in the last run
-- WARN if only soft-band checks failed
-- PASS otherwise
```

Pair this with a tiny Python script (a small program file) that updates `dq_scorecard_current` after your automated checks run. The scorecard then stays alive instead of turning into a slide that goes stale after the offsite.

---

Full explanation: [How to document data quality so other teams trust your tables](https://analyticsmadesimple.com/tutorials/documenting-quality-so-others-trust-you/)
