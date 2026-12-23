# How to use Python and SQL together for data analysis

> Companion code for [How to use Python and SQL together for data analysis](https://analyticsmadesimple.com/tutorials/python-and-sql-together/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)
- [`example_3.py`](./example_3.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Push filters to SQL

A classic mistake is to run `SELECT * FROM enormous_table`, load the whole result into pandas, and only then filter it. Your laptop then spends its time downloading rows it will throw away. Instead, push your filter conditions and your column list down into the query (a written request for data from a database) so the database does that work.

```python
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
```

**Example output:**

## Pull totals, then polish in Python

Another strong hybrid is to let SQL do the heavy grouping and adding up, then use pandas for presentation logic, a second merge, or a quick what-if scenario.

```python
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
```

**Example:**

## A small end-to-end workflow

Here is a sketch you can adapt:

```python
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
```

The recipe is small functions, SQL at the edge, pandas in the middle, and printed checks for trust. It is how a grown-up hybrid workflow (the sequence of steps you follow from raw data to finished result) looks.

---

Full explanation: [How to use Python and SQL together for data analysis](https://analyticsmadesimple.com/tutorials/python-and-sql-together/)
