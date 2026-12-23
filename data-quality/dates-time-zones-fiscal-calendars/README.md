# How to handle dates, time zones, and fiscal calendars in your reports

> Companion code for [How to handle dates, time zones, and fiscal calendars in your reports](https://analyticsmadesimple.com/tutorials/dates-time-zones-fiscal-calendars/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)
- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## SQL casting patterns

The exact functions differ by database, but the ideas carry over. Parse with an explicit format when the source is sloppy text. Use timestamp-with-time-zone types when your engine supports them and your team understands its session zone rules. Always document what one row means (analysts call this the grain), for example whether a column is a day key or an instant.

```sql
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
```

In production you will use your warehouse's own function, such as `CONVERT_TIMEZONE` or `AT TIME ZONE`. The quality rule stays the same. Parse once, convert on purpose, save the business day you will sort rows by before totaling, and never re-parse free text in every dashboard extract.

## Python casting patterns

In pandas, the `to_datetime` function helps a lot when you respect time zones. Python 3.9 and later also include `zoneinfo` in the standard library, which reads the same zone names described above.

```python
from datetime import datetime
from zoneinfo import ZoneInfo

import pandas as pd

rows = [
    {"order_id": 101, "ordered_at": "2024-03-10 01:30:00", "store_tz": "America/New_York", "amount": 42.50},
    {"order_id": 102, "ordered_at": "2024-03-10 03:15:00", "store_tz": "America/New_York", "amount": 18.00},
    {"order_id": 103, "ordered_at": "2024-03-10 23:45:00", "store_tz": "America/Los_Angeles", "amount": 90.00},
    {"order_id": 104, "ordered_at": "2024-03-11 09:05:00", "store_tz": "America/Chicago", "amount": 12.00},
]
df = pd.DataFrame(rows)

# Source times are "wall clock at the store" without offset.
# Localize per row using the store zone, then convert to UTC for storage.
def to_utc(row):
    local = datetime.fromisoformat(row["ordered_at"]).replace(
        tzinfo=ZoneInfo(row["store_tz"])
    )
    return local.astimezone(ZoneInfo("UTC"))

df["ordered_at_utc"] = df.apply(to_utc, axis=1)
df["local_business_date"] = df.apply(
    lambda r: r["ordered_at_utc"].astimezone(ZoneInfo(r["store_tz"])).date(),
    axis=1,
)
df["utc_calendar_date"] = df["ordered_at_utc"].dt.date

print(df[["order_id", "store_tz", "ordered_at_utc", "local_business_date", "utc_calendar_date"]])
```

Here is what that code prints, shown as an image.

## A worked example: the missing Sunday and the fiscal week

Suppose you naively run `GROUP BY DATE(ordered_at_utc)` for a "US sales by day" chart. Order 103 can then land on a different day than the store actually lived. And if you ignore fiscal weeks and only show calendar weeks that start on Sunday, finance's Monday-start report will not match your chart. Neither chart is wrong on its own, because they answer different questions.

```python
import pandas as pd
from datetime import date

# Build on the UTC conversion from above (df already has local_business_date)
# Toy fiscal calendar: fiscal_week starts Monday (ISO-like for this example)

def fiscal_week_start(d: date) -> date:
    # Monday = 0 in date.weekday()
    return date.fromordinal(d.toordinal() - d.weekday())

summary = (
    df.assign(fiscal_week_start=df["local_business_date"].map(fiscal_week_start))
    .groupby(["local_business_date", "fiscal_week_start"], as_index=False)
    .agg(revenue=("amount", "sum"), orders=("order_id", "count"))
    .sort_values("local_business_date")
)
print(summary)

# Compare with a misleading UTC-day rollup
misleading = (
    df.assign(utc_day=df["ordered_at_utc"].dt.date)
    .groupby("utc_day", as_index=False)
    .agg(revenue=("amount", "sum"))
)
print(misleading)
```

Run both summaries side by side in a notebook (a document that mixes code and its results) once. The gap between them is your best training material for stakeholders. You are not being picky, because you are preventing a 12% "drop" that was really a time zone boundary.

---

Full explanation: [How to handle dates, time zones, and fiscal calendars in your reports](https://analyticsmadesimple.com/tutorials/dates-time-zones-fiscal-calendars/)
