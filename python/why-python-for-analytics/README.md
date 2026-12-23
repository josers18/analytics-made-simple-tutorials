# Why Python for analytics (and when to stay in SQL or Sheets)

> Companion code for [Why Python for analytics (and when to stay in SQL or Sheets)](https://analyticsmadesimple.com/tutorials/why-python-for-analytics/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)
- [`example.py`](./example.py)

## How to run

- `example.py` needs your own `orders.csv` input file.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: same job, three shapes

**SQL approach**, for when this lives in a table named `orders`:

```sql
SELECT
  region,
  SUM(revenue) AS total_revenue
FROM orders
GROUP BY region
HAVING SUM(revenue) > 10000
ORDER BY total_revenue DESC;
```

That stays just as tidy when `orders` has five million rows in it, because you never download the whole universe just to count a region total.

**Python / pandas approach**, for when you have a CSV on disk and will rerun the clean every Monday:

```python
import pandas as pd

orders = pd.read_csv("orders.csv")

by_region = (
    orders.groupby("region", as_index=False)["revenue"]
    .sum()
    .rename(columns={"revenue": "total_revenue"})
)

result = by_region[by_region["total_revenue"] > 10000].sort_values(
    "total_revenue", ascending=False
)

print(result)
```

Same math, different home. The Python version becomes valuable once "orders.csv" is actually twelve files, three date formats, and a step that drops internal test orders using a rule SQL does not own yet.

---

Full explanation: [Why Python for analytics (and when to stay in SQL or Sheets)](https://analyticsmadesimple.com/tutorials/why-python-for-analytics/)
