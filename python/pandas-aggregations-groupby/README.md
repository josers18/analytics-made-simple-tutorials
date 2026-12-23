# How to summarize data with groupby in pandas

> Companion code for [How to summarize data with groupby in pandas](https://analyticsmadesimple.com/tutorials/pandas-aggregations-groupby/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)
- [`example_3.py`](./example_3.py)
- [`example_4.py`](./example_4.py)
- [`example_5.py`](./example_5.py)
- [`example_6.py`](./example_6.py)
- [`queries.sql`](./queries.sql)
- [`hello_orders.csv`](./hello_orders.csv) (practice data)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## First aggregations: sum, mean, count

Using the familiar orders file:

```python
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
```

**Example output:**

## Multiple aggregations with agg

Real questions rarely want only a sum. They usually want sum and count and maybe average, all in one table, so you are not stitching three separate results together by hand.

```python
summary = (
    orders.groupby("region", as_index=False)
    .agg(
        total_revenue=("revenue", "sum"),
        avg_revenue=("revenue", "mean"),
        order_count=("order_id", "count"),
    )
    .sort_values("total_revenue", ascending=False)
)

print(summary)
```

**Example:**

## Worked example: sales by region before and after

**After** (region grain):

```python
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
```

That `pct_of_total` column is a common slide request, and it is worth noticing that it is calculated on the aggregated table, not by averaging percentages at the order level. Percent of total is a post-aggregation story. Mixing levels is exactly how people end up with "math that does not add to 100%," and then have to argue about it in a meeting.

Equivalent SQL:

```sql
SELECT
  region,
  SUM(revenue) AS total_revenue,
  AVG(revenue) AS avg_revenue,
  COUNT(*) AS order_count
FROM orders
GROUP BY region
ORDER BY total_revenue DESC;
```

This SQL does the same as the pandas groupby above: for each region it adds up revenue, averages it, and counts orders, then lists the regions from highest total to lowest. Seeing both versions side by side shows that the grouping idea is the same in either tool.

## Grouping by more than one column

Multi-key groups are normal: region and month, team and status, product and channel. Pass a list to `groupby` and it handles the rest.

```python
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
```

**Example:**

## reset_index and the shape of the result

For handoffs to Sheets, business intelligence tools, or teammates who would rather not deal with an index at all, prefer the flat DataFrame. A later post in this series cares specifically about export shapes, so it helps to start clean now.

```python
s = orders.groupby("region")["revenue"].sum()
flat = s.reset_index(name="total_revenue")
print(flat)
```

## Sanity checks that catch bad groupbys

Aggregation errors tend to be quiet ones. The code runs without complaint, the resulting number looks reasonably round, and someone puts it straight into a slide before anyone double-checks it. Build a short checklist into your muscle memory so that does not happen to you.

```python
# 1) Detail total vs group totals for an additive metric
detail_total = orders["revenue"].sum()
group_total = by_region["total_revenue"].sum()
print(detail_total, group_total, detail_total == group_total)

# 2) Row counts
print(len(orders), by_region["order_count"].sum())

# 3) Unexpected group labels
print(by_region["region"].tolist())
```

If the detail total and the group total disagree, you likely filtered one side and not the other, or you aggregated a column that stopped being purely additive after a join exploded some rows. If the order counts disagree with `len(orders)`, you may have dropped null keys from the group column, since pandas can exclude them from groups depending on version and settings. Glance at `orders["region"].isna().sum()` whenever a count looks short.

---

Full explanation: [How to summarize data with groupby in pandas](https://analyticsmadesimple.com/tutorials/pandas-aggregations-groupby/)
