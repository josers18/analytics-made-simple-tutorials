-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to build a personal checklist for checking AI-generated work (https://analyticsmadesimple.com/tutorials/building-a-personal-ai-checklist/)
-- License: MIT

-- Pre-ship micro check (keep next to the AI draft). 1) Grain uniqueness on the business key. 2) One-day totals vs trusted dashboard
SELECT COUNT(*) AS rows_n,
       COUNT(DISTINCT order_id) AS orders_n,
       ROUND(SUM(amount), 2) AS revenue
FROM analytics.certified.weekly_order_facts
WHERE week_end_date = DATE '2026-02-28';
