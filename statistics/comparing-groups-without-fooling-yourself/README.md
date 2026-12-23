# How to compare customer groups without fooling yourself

> Companion code for [How to compare customer groups without fooling yourself](https://analyticsmadesimple.com/tutorials/comparing-groups-without-fooling-yourself/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## SQL sketch: rates with counts, not rates alone

The gap shrinks from about 10 points overall to about 2 points after the mix is aligned. That gap is still worth studying. It is not “Pro doubles annual conversion for everyone.” The product decision changes as a result. You might improve how Basic handles returning users. Or you might test Pro’s value on new users with a real experiment, instead of pushing everyone based on a blended rate.

```sql
SELECT
  plan_tier,
  user_segment,
  COUNT(*) AS users,
  SUM(converted_annual) AS conversions,
  ROUND(100.0 * SUM(converted_annual) / COUNT(*), 1) AS conv_pct
FROM annual_billing_eligible
WHERE eligible_date BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
  AND country IN ('US', 'CA', 'GB')  -- shared frame
GROUP BY 1, 2
ORDER BY 1, 2;
```

Always select the counts. Future you will be grateful when someone asks whether that 25% is based on 12 people.

---

Full explanation: [How to compare customer groups without fooling yourself](https://analyticsmadesimple.com/tutorials/comparing-groups-without-fooling-yourself/)
