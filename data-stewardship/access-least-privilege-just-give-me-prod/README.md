# What to do when a coworker asks for access to your company's production database

> Companion code for [What to do when a coworker asks for access to your company's production database](https://analyticsmadesimple.com/tutorials/access-least-privilege-just-give-me-prod/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Request C: "I need to remove bad test orders in prod"

And here is a sketch of what the custodian might set up in the warehouse. It is illustrative, so treat it as a pattern:

```sql
-- Illustrative only: patterns, not a copy-paste for every cloud
-- 1) Prefer role per purpose, not per person forever
CREATE ROLE analyst_orders_certified_read;
GRANT SELECT ON analytics.certified.weekly_order_facts
  TO ROLE analyst_orders_certified_read;

-- 2) Identified contact data in a separate role
CREATE ROLE support_customer_contact_read;
GRANT SELECT ON analytics.restricted.customer_contact
  TO ROLE support_customer_contact_read;

-- 3) Time-box by process: calendar reminder + scheduled revoke job
-- (Platform-specific: temporary grants, access reviews, SCIM)
-- Steward tracks; custodian applies REVOKE when the ticket ends.

-- 4) Never grant accountadmin-equivalent to shared human users
-- for "speed." Use break-glass with logging instead.
```

Quality still matters when access is tight. People ask for broader access when the certified tables are wrong or late. The real problem is then quality or the pipeline, dressed up as an access request. Keep those checks healthy with the habits in the [series on data quality](https://analyticsmadesimple.com/series/data-quality/).

## Masked views and column discipline

Suppose ten people need customer-level rows but only two need email. Do not grant the wide table to all ten. Publish a view instead. A view is a saved query that shows only the columns you choose:

```sql
CREATE VIEW analytics.certified.customer_analytics AS
SELECT
  customer_id_hash,
  signup_week,
  region_code,
  plan_tier,
  is_churned
FROM analytics.restricted.customer_full;
-- email, phone, legal_name intentionally omitted
```

Document the view on its catalog card. Mark it Certified only if its freshness and row meaning are honest. "Masked" does not mean "harmless," because a location plus a rare plan tier can still point to one person. That is why the sensitivity notes belong on the card.

---

Full explanation: [What to do when a coworker asks for access to your company's production database](https://analyticsmadesimple.com/tutorials/access-least-privilege-just-give-me-prod/)
