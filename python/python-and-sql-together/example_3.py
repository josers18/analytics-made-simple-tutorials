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

def pull_brand_orders(con, brand: str, start_date: str) -> pd.DataFrame:
    sql = """
    SELECT order_id, brand, order_date, amount, region
    FROM orders
    WHERE brand = ?
      AND order_date >= ?
    """
    df = pd.read_sql_query(sql, con, params=(brand, start_date))
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    print(f"pulled brand={brand} rows={len(df)} null_amounts={df['amount'].isna().sum()}")
    return df

def region_share(df: pd.DataFrame) -> pd.DataFrame:
    g = (
        df.groupby("region", dropna=False, as_index=False)
        .agg(orders=("order_id", "count"), revenue=("amount", "sum"))
    )
    g["revenue_share"] = g["revenue"] / g["revenue"].sum()
    return g.sort_values("revenue", ascending=False)

sample = pull_brand_orders(con, "A", "2024-06-01")
print(region_share(sample))
con.close()
