# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to summarize data with groupby in pandas (https://analyticsmadesimple.com/tutorials/pandas-aggregations-groupby/)
# License: MIT

import pandas as pd

orders = pd.read_csv("hello_orders.csv")

# Total revenue by region (Series indexed by region)
totals = orders.groupby("region")["revenue"].sum()
print(totals)

# Same idea as a DataFrame with a normal region column
totals_df = (
    orders.groupby("region", as_index=False)["revenue"]
    .sum()
    .rename(columns={"revenue": "total_revenue"})
)
print(totals_df)

# Average order size by region
avg_df = (
    orders.groupby("region", as_index=False)["revenue"]
    .mean()
    .rename(columns={"revenue": "avg_revenue"})
)
print(avg_df)

# Number of orders by region
counts = orders.groupby("region").size().reset_index(name="order_count")
print(counts)

import pandas as pd

orders = pd.DataFrame(
    {
        "order_id": [1, 2, 3, 4, 5],
        "region": ["East", "West", "East", "South", "West"],
        "revenue": [4200, 8100, 6900, 1500, 3200],
    }
)

by_region = (
    orders.groupby("region", as_index=False)
    .agg(
        total_revenue=("revenue", "sum"),
        avg_revenue=("revenue", "mean"),
        order_count=("order_id", "count"),
    )
    .sort_values("total_revenue", ascending=False)
    .reset_index(drop=True)
)

print(by_region)

# Optional: share of total revenue
by_region["pct_of_total"] = (
    by_region["total_revenue"] / by_region["total_revenue"].sum()
)
print(by_region)

# Toy extension: add a channel column
orders["channel"] = ["web", "web", "store", "web", "store"]

by_region_channel = (
    orders.groupby(["region", "channel"], as_index=False)
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("order_id", "count"),
    )
    .sort_values(["region", "total_revenue"], ascending=[True, False])
)

print(by_region_channel)
