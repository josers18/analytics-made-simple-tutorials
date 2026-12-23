# How data moves from source systems to a dashboard: the four stages of a data pipeline

> Companion code for [How data moves from source systems to a dashboard: the four stages of a data pipeline](https://analyticsmadesimple.com/tutorials/sources-land-transform-serve/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A tiny SQL sketch of the transform

The real model may be fifty lines long with tests. The idea often looks like this.

```sql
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
```

Here is what that kind of model tries to produce, using made-up numbers.

---

Full explanation: [How data moves from source systems to a dashboard: the four stages of a data pipeline](https://analyticsmadesimple.com/tutorials/sources-land-transform-serve/)
