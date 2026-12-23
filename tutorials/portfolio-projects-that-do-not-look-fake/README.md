# Portfolio projects that do not look fake

> Companion code for [Portfolio projects that do not look fake](https://analyticsmadesimple.com/tutorials/portfolio-projects-that-do-not-look-fake/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Method sketch in SQL

You can argue with those rules, and that is a good sign. Rules that can be argued with are what grown-up analytics looks like, while hidden rules only give fake polish.

```sql
WITH renewing AS (
  SELECT
    a.account_id,
    a.arr,
    a.contract_end_date,
    a.csm_owner
  FROM accounts a
  WHERE a.plan_tier <> 'free'
    AND a.is_internal = FALSE
    AND a.in_legal_dispute = FALSE
    AND a.contract_end_date BETWEEN CURRENT_DATE
      AND CURRENT_DATE + INTERVAL '60 days'
),
usage AS (
  SELECT
    account_id,
    SUM(CASE WHEN month_offset = 0 THEN active_seats END) AS seats_m0,
    SUM(CASE WHEN month_offset = 1 THEN active_seats END) AS seats_m1
  FROM account_monthly_usage
  GROUP BY 1
),
tickets AS (
  SELECT
    account_id,
    COUNT(*) AS sev1_45d
  FROM support_tickets
  WHERE severity = 1
    AND created_at >= CURRENT_DATE - INTERVAL '45 days'
  GROUP BY 1
)
SELECT
  r.account_id,
  r.arr,
  r.contract_end_date,
  r.csm_owner,
  CASE
    WHEN u.seats_m1 IS NULL OR u.seats_m1 = 0 THEN NULL
    ELSE (u.seats_m0 - u.seats_m1) * 1.0 / u.seats_m1
  END AS seat_drop_pct,
  COALESCE(t.sev1_45d, 0) AS sev1_45d,
  CASE
    WHEN COALESCE(t.sev1_45d, 0) >= 2 THEN TRUE
    WHEN u.seats_m1 IS NOT NULL
      AND u.seats_m1 > 0
      AND (u.seats_m0 - u.seats_m1) * 1.0 / u.seats_m1 >= 0.30
      THEN TRUE
    ELSE FALSE
  END AS at_risk_v1
FROM renewing r
LEFT JOIN usage u USING (account_id)
LEFT JOIN tickets t USING (account_id);
```

---

Full explanation: [Portfolio projects that do not look fake](https://analyticsmadesimple.com/tutorials/portfolio-projects-that-do-not-look-fake/)
