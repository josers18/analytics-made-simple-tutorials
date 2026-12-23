# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to make your data analysis reproducible when you work alone (https://analyticsmadesimple.com/tutorials/reproducibility-for-solo-analysts/)
# License: MIT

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
