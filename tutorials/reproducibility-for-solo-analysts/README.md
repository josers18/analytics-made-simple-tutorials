# How to make your data analysis reproducible when you work alone

> Companion code for [How to make your data analysis reproducible when you work alone](https://analyticsmadesimple.com/tutorials/reproducibility-for-solo-analysts/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)
- [`example.py`](./example.py)
- [`params.yaml`](./params.yaml) (practice data)

## How to run

- `example.py` needs your own `data/snapshot/customers.parquet` input file.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: re-running Q1 churn

Here is the core labeling logic in SQL, simplified:

```sql
WITH base AS (
  SELECT
    c.customer_id,
    c.segment,
    c.first_paid_date,
    c.last_paid_activity_date
  FROM analytics.snap_customers_20260331 c
  WHERE c.first_paid_date <= DATE '2026-03-31' - INTERVAL '14 days'
),
labeled AS (
  SELECT
    customer_id,
    segment,
    CASE
      WHEN last_paid_activity_date
        < DATE '2026-03-31' - INTERVAL '28 days'
      THEN 1 ELSE 0
    END AS churned_flag
  FROM base
)
SELECT
  segment,
  COUNT(*) AS customers,
  SUM(churned_flag) AS churned,
  SUM(churned_flag) * 1.0 / COUNT(*) AS logo_churn_rate
FROM labeled
GROUP BY 1
ORDER BY 1;
```

Here is a sketch of a Python runner that keeps the settings out of long SQL strings:

```python
from pathlib import Path
import yaml
import pandas as pd

PARAMS = yaml.safe_load(Path("params.yaml").read_text())
OUT = Path("outputs") / PARAMS["as_of_date"]
OUT.mkdir(parents=True, exist_ok=True)

# In real life: read from warehouse snapshot or local parquet
df = pd.read_parquet("data/snapshot/customers.parquet")

as_of = pd.Timestamp(PARAMS["as_of_date"])
min_start = as_of - pd.Timedelta(days=PARAMS["min_tenure_days"])
gap = pd.Timedelta(days=PARAMS["churn_gap_days"])

eligible = df[df["first_paid_date"] <= min_start].copy()
eligible["churned_flag"] = (
    eligible["last_paid_activity_date"] < (as_of - gap)
).astype(int)

summary = (
    eligible.groupby("segment", as_index=False)
    .agg(customers=("customer_id", "count"), churned=("churned_flag", "sum"))
)
summary["logo_churn_rate"] = summary["churned"] / summary["customers"]
summary.to_csv(OUT / "churn_by_segment.csv", index=False)
print(summary)
```

This Python runner reads the settings file, makes a dated output folder, loads the customer snapshot, and uses the settings to decide who is old enough to count and how long a gap means churn. Because every number comes from the settings file, rerunning last quarter's analysis is a matter of changing one date.

---

Full explanation: [How to make your data analysis reproducible when you work alone](https://analyticsmadesimple.com/tutorials/reproducibility-for-solo-analysts/)
