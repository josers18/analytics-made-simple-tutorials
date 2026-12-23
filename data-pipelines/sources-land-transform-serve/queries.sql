-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How data moves from source systems to a dashboard: the four stages of a data pipeline (https://analyticsmadesimple.com/tutorials/sources-land-transform-serve/)
-- License: MIT

-- conceptual transform (not a full production model)
SELECT
  CAST(invoice_ts AS DATE) AS revenue_date,
  customer_id,
  SUM(amount_usd) AS gross_amount,
  SUM(refund_usd) AS refund_amount,
  SUM(amount_usd) - SUM(refund_usd) AS net_revenue
FROM raw.billing_invoices
WHERE is_test_account = FALSE
  AND status IN ('paid', 'partially_refunded')
GROUP BY 1, 2;
