-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to document data quality so other teams trust your tables (https://analyticsmadesimple.com/tutorials/documenting-quality-so-others-trust-you/)
-- License: MIT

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
