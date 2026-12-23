-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How a data catalog settles which copy of your company's data is correct (https://analyticsmadesimple.com/tutorials/catalogs-and-where-is-the-truth/)
-- License: MIT

-- Example guardrail comment in a BI-facing view
-- Certified grain: one row per order_id x week_end_date
-- Do NOT join to raw.checkout_orders for board metrics
-- Do NOT filter week_end_date = CURRENT_DATE for "final" weekly revenue
-- Definition: wiki/metrics/weekly-net-revenue
CREATE VIEW analytics.certified.v_weekly_order_facts AS
SELECT *
FROM analytics.certified.weekly_order_facts;
