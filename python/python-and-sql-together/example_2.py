# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to use Python and SQL together for data analysis (https://analyticsmadesimple.com/tutorials/python-and-sql-together/)
# License: MIT

import sqlite3
import pandas as pd

# Demo database in memory (stand-in for warehouse / Postgres / BigQuery)
con = sqlite3.connect(":memory:")

# Seed a tiny "warehouse" table
seed = pd.DataFrame(
    {
        "order_id": [1, 2, 3, 4, 5, 6],
        "brand": ["A", "A", "B", "A", "B", "A"],
        "order_date": [
            "2024-05-01",
            "2024-06-02",
            "2024-06-03",
            "2024-06-10",
            "2024-04-01",
            "2024-06-20",
        ],
        "amount": [10.0, 15.0, 40.0, 12.0, 8.0, 22.0],
        "region": ["East", "East", "West", "West", "East", "East"],
    }
)
seed.to_sql("orders", con, index=False, if_exists="replace")

# Good: filter and select in SQL
sql = """
SELECT
  order_id,
  brand,
  order_date,
  amount,
  region
FROM orders
WHERE brand = ?
  AND order_date >= ?
"""

params = ("A", "2024-06-01")
orders_a = pd.read_sql_query(sql, con, params=params)
print(orders_a)
print("rows pulled", len(orders_a))

agg_sql = """
SELECT
  region,
  COUNT(*) AS orders,
  SUM(amount) AS revenue
FROM orders
WHERE order_date >= ?
GROUP BY region
ORDER BY revenue DESC
"""

by_region = pd.read_sql_query(agg_sql, con, params=("2024-06-01",))

# Python polish: share of revenue, friendly labels, export-ready columns
by_region["revenue_share"] = by_region["revenue"] / by_region["revenue"].sum()
by_region["revenue_share_pct"] = (by_region["revenue_share"] * 100).round(1)
by_region["region_label"] = by_region["region"].fillna("Unknown")

print(by_region)

# Optional: merge a small mapping table that lives only as a CSV
region_owner = pd.DataFrame(
    {
        "region": ["East", "West"],
        "owner": ["East lead", "West lead"],
    }
)
handoff = pd.merge(by_region, region_owner, how="left", on="region", validate="one_to_one")
print(handoff)
