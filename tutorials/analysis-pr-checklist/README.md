# A review checklist for data analysis before numbers go to your board

> Companion code for [A review checklist for data analysis before numbers go to your board](https://analyticsmadesimple.com/tutorials/analysis-pr-checklist/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A worked example: the “improved” revenue join

Here is the old query (a request that asks a database for data), which has one row per invoice header:

```sql
SELECT
  DATE_TRUNC('week', i.invoice_date) AS week,
  SUM(i.amount) AS revenue
FROM invoices i
WHERE i.status = 'paid'
GROUP BY 1;
```

This is the original query: it adds up the amount on each paid invoice by week, with one row per invoice. Keep it in mind, because the change being reviewed adds a join that can count each invoice more than once.

Here is the new query, which joins the line items without care:

```sql
SELECT
  DATE_TRUNC('week', i.invoice_date) AS week,
  SUM(i.amount) AS revenue
FROM invoices i
JOIN invoice_lines l ON l.invoice_id = i.invoice_id
WHERE i.status = 'paid'
GROUP BY 1;
```

The checklist catches four failures.

A corrected version either stays at one row per invoice or sums the line amounts explicitly:

```sql
SELECT
  DATE_TRUNC('week', i.invoice_date) AS week,
  SUM(l.line_amount) AS revenue
FROM invoices i
JOIN invoice_lines l ON l.invoice_id = i.invoice_id
WHERE i.status = 'paid'
GROUP BY 1;

-- self-check idea
-- SELECT invoice_id, COUNT(*) FROM invoice_lines GROUP BY 1 HAVING COUNT(*) > 1;
```

This corrected query adds up the individual line amounts instead of the invoice total, so an invoice with three lines is counted once, through its three parts. The commented line at the end is a quick check that lists invoices with more than one line, which are the ones the old version would have counted twice.

Here are sample self-check queries that authors can paste into the PR.

```sql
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
```

If `joined_rows` is much larger than `invoice_rows`, then any sum of header fields after the join is a red alert.

---

Full explanation: [A review checklist for data analysis before numbers go to your board](https://analyticsmadesimple.com/tutorials/analysis-pr-checklist/)
