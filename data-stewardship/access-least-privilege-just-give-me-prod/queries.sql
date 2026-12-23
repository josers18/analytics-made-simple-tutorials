-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: What to do when a coworker asks for access to your company's production database (https://analyticsmadesimple.com/tutorials/access-least-privilege-just-give-me-prod/)
-- License: MIT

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

CREATE VIEW analytics.certified.customer_analytics AS
SELECT
  customer_id_hash,
  signup_week,
  region_code,
  plan_tier,
  is_churned
FROM analytics.restricted.customer_full;
-- email, phone, legal_name intentionally omitted
