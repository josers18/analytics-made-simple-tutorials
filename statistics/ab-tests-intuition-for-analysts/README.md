# A/B tests intuition for analysts

> Companion code for [A/B tests intuition for analysts](https://analyticsmadesimple.com/tutorials/ab-tests-intuition-for-analysts/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A minimal analysis query

Now comes the decision conversation. The main metric looks positive and the safety metrics are healthy, and most of the lift shows up on desktop in an exploratory cut. You have three sensible options. You can ship to everyone if the overall effect clears the business bar and mobile is not harmed. You can ship to desktop only if engineering can target it. Or you can run a short follow-up focused on mobile wording. What you should not do is declare that mobile users love it too based on a noisy +0.2 point slice, or restart the same test and stop at the first green hour.

```sql
SELECT
  variant,
  COUNT(DISTINCT user_id) AS users,
  COUNT(DISTINCT CASE WHEN purchased = 1 THEN user_id END) AS buyers,
  ROUND(
    100.0 * COUNT(DISTINCT CASE WHEN purchased = 1 THEN user_id END)
      / COUNT(DISTINCT user_id),
    2
  ) AS purchase_rate_pct
FROM exp_checkout_copy_exposure e
LEFT JOIN exp_checkout_copy_outcomes o
  USING (user_id, variant)
WHERE e.first_exposed_at >= TIMESTAMP '2026-09-01'
  AND e.first_exposed_at <  TIMESTAMP '2026-09-22'
GROUP BY variant
ORDER BY variant;
```

This query counts, for each version of the test, how many people saw the page, how many of them bought, and the share who bought, as a percentage. It only counts people who first saw the page during the three test weeks, so late arrivals do not skew either version.

---

Full explanation: [A/B tests intuition for analysts](https://analyticsmadesimple.com/tutorials/ab-tests-intuition-for-analysts/)
