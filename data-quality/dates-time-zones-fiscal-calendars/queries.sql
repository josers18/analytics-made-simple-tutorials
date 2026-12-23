-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to handle dates, time zones, and fiscal calendars in your reports (https://analyticsmadesimple.com/tutorials/dates-time-zones-fiscal-calendars/)
-- License: MIT

-- Example style (adjust types to your warehouse dialect)
-- Goal: parse messy text, store UTC-ish instants, derive local business day

WITH raw AS (
  SELECT * FROM (
    VALUES
      (101, '2024-03-10 01:30:00', 'America/New_York', 42.50),
      (102, '2024-03-10 03:15:00', 'America/New_York', 18.00),
      (103, '2024-03-10 23:45:00', 'America/Los_Angeles', 90.00),
      (104, '03/11/2024 9:05 AM', 'America/Chicago', 12.00)
  ) AS t(order_id, ordered_at_text, store_tz, amount)
),
parsed AS (
  SELECT
    order_id,
    store_tz,
    amount,
    -- Prefer a single parsing strategy in real pipelines; shown as illustration
    CASE
      WHEN ordered_at_text LIKE '____-__-__%'
        THEN CAST(ordered_at_text AS TIMESTAMP)
      ELSE TO_TIMESTAMP(
        -- US-style text needs an explicit format (Postgres, Snowflake, Redshift, Oracle)
        ordered_at_text, 'MM/DD/YYYY HH12:MI AM'
      )
    END AS ordered_at_naive
  FROM raw
)
SELECT
  order_id,
  store_tz,
  amount,
  ordered_at_naive,
  -- Business day in the store's zone (engine-specific convert)
  -- CAST(ordered_at_utc AT TIME ZONE store_tz AS DATE) AS local_business_date
  CAST(ordered_at_naive AS DATE) AS naive_date_key
FROM parsed
ORDER BY order_id;
