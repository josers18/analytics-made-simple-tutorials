# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to handle dates, time zones, and fiscal calendars in your reports (https://analyticsmadesimple.com/tutorials/dates-time-zones-fiscal-calendars/)
# License: MIT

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
