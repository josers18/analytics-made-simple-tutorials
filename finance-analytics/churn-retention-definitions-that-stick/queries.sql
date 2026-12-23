-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to define customer churn and retention so everyone agrees (https://analyticsmadesimple.com/tutorials/churn-retention-definitions-that-stick/)
-- License: MIT

SELECT
  SUM(start_mrr) AS start_mrr,
  SUM(CASE WHEN end_mrr = 0 THEN start_mrr ELSE 0 END) AS churned_mrr,
  SUM(CASE WHEN end_mrr > 0 AND end_mrr < start_mrr
           THEN start_mrr - end_mrr ELSE 0 END) AS contraction_mrr,
  SUM(CASE WHEN end_mrr > start_mrr
           THEN end_mrr - start_mrr ELSE 0 END) AS expansion_mrr
FROM account_mrr_snapshot
WHERE cohort_month = DATE '2026-04-01';
