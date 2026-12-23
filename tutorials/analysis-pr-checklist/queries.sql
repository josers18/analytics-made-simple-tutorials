-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: A review checklist for data analysis before numbers go to your board (https://analyticsmadesimple.com/tutorials/analysis-pr-checklist/)
-- License: MIT

SELECT
  DATE_TRUNC('week', i.invoice_date) AS week,
  SUM(i.amount) AS revenue
FROM invoices i
WHERE i.status = 'paid'
GROUP BY 1;

SELECT
  DATE_TRUNC('week', i.invoice_date) AS week,
  SUM(i.amount) AS revenue
FROM invoices i
JOIN invoice_lines l ON l.invoice_id = i.invoice_id
WHERE i.status = 'paid'
GROUP BY 1;

SELECT
  DATE_TRUNC('week', i.invoice_date) AS week,
  SUM(l.line_amount) AS revenue
FROM invoices i
JOIN invoice_lines l ON l.invoice_id = i.invoice_id
WHERE i.status = 'paid'
GROUP BY 1;

-- self-check idea
-- SELECT invoice_id, COUNT(*) FROM invoice_lines GROUP BY 1 HAVING COUNT(*) > 1;

-- uniqueness of invoice header
SELECT invoice_id, COUNT(*) AS n
FROM invoices
GROUP BY 1
HAVING COUNT(*) > 1;

-- fan-out risk
SELECT
  COUNT(*) AS invoice_rows,
  (SELECT COUNT(*) FROM invoices i JOIN invoice_lines l ON l.invoice_id = i.invoice_id) AS joined_rows
FROM invoices;
