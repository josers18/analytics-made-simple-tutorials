# Selecting, filtering, and sorting in pandas

> Companion code for [Selecting, filtering, and sorting in pandas](https://analyticsmadesimple.com/tutorials/pandas-select-filter-sort/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)
- [`example_3.py`](./example_3.py)
- [`example_4.py`](./example_4.py)
- [`example_5.py`](./example_5.py)
- [`example_6.py`](./example_6.py)
- [`example_7.py`](./example_7.py)
- [`example_8.py`](./example_8.py)
- [`example_9.py`](./example_9.py)
- [`queries.sql`](./queries.sql)
- [`hello_orders.csv`](./hello_orders.csv) (practice data)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Selecting columns

Start with the sample orders table from the earlier posts, or with any tidy table of your own, where each row is one order and each column is one field.

```python
import pandas as pd

orders = pd.read_csv("hello_orders.csv")

# One column as a Series
regions = orders["region"]

# Several columns as a DataFrame (note the double brackets)
slim = orders[["order_id", "region", "revenue"]]

print(slim.head())
```

Double brackets feel odd until they become habit. A single column name gives back a Series, which is one column on its own, while a list of names gives back a DataFrame, which is a small table. If you need a one-column DataFrame on purpose, so you can keep using table methods, write `[["revenue"]]`.

## Filtering rows with boolean masks

A boolean mask is a column of True and False values, one for each row, that answers a yes-or-no question about that row. Put the mask inside brackets and pandas keeps only the rows marked True.

```python
# Rows where region is East
east = orders[orders["region"] == "East"]

# Rows with revenue over 5000
big = orders[orders["revenue"] > 5000]

print(east)
print(big)
```

**Example output:**

You can combine conditions with `&` (and), `|` (or), and `~` (not). Always wrap each comparison in parentheses, because without them Python groups the pieces in the wrong order.

```python
east_big = orders[
    (orders["region"] == "East") & (orders["revenue"] > 5000)
]

west_or_south = orders[orders["region"].isin(["West", "South"])]

print(east_big)
print(west_or_south)
```

**Example:**

## Sorting

Sorting does not change what the data means. It only changes how the rows are presented, and therefore which rows you see first when you ask for the top of the table with `head`.

```python
by_revenue = orders.sort_values("revenue", ascending=False)

by_region_then_revenue = orders.sort_values(
    ["region", "revenue"], ascending=[True, False]
)

print(by_revenue)
print(by_region_then_revenue)
```

**Example output:**

## loc and iloc, lightly

You will see `loc` and `iloc` everywhere online, and the short version is simple:

```python
# Same filter + column project with loc
east_ids = orders.loc[orders["region"] == "East", ["order_id", "revenue"]]

# First three rows, first two columns by position
corner = orders.iloc[:3, :2]

print(east_ids)
print(corner)
```

For most analytics work, `df[mask][columns]` or a careful `loc` is enough. There is no prize for obscure indexing tricks, and the clear version is the one your team can review. Clarity ships.

## Chaining carefully

Chaining means stacking several operations into one expression. It can read like an assembly line, but it turns into a debugging headache when you cannot see what any single step produced.

```python
# Clear chain: parentheses let you break lines
result = (
    orders.loc[orders["revenue"] > 3000, ["order_id", "region", "revenue"]]
    .sort_values("revenue", ascending=False)
    .reset_index(drop=True)
)

print(result)
```

The call `reset_index(drop=True)` renumbers the rows from 0 again after filtering, which is tidy before you export. When you are still learning, or when a step deserves a comment about a business rule such as “exclude the internal test region,” prefer named intermediate variables.

```python
# Same logic, easier to debug
active = orders[orders["revenue"] > 3000]
slim = active[["order_id", "region", "revenue"]]
result = slim.sort_values("revenue", ascending=False).reset_index(drop=True)
```

Both versions are professional, but the second is kinder when a reviewer asks what step two does, because you can point to a named line and print it.

## Worked example: from full table to answer

Here is the business request: “Show West and East orders over $4,000, with only the id, region, and revenue, and put the highest revenue first.”

```python
import pandas as pd

orders = pd.read_csv("hello_orders.csv")

answer = (
    orders[
        orders["region"].isin(["East", "West"])
        & (orders["revenue"] > 4000)
    ][["order_id", "region", "revenue"]]
    .sort_values("revenue", ascending=False)
    .reset_index(drop=True)
)

print(answer)
```

The expected rows are order 2 (West, 8100), order 3 (East, 6900), and order 1 (East, 4200). South is left out because of its region, and the West order of 3200 is left out because it falls under the threshold. That is the whole game. Filter the rows, pick the columns, then sort.

Here is the same request written in SQL, so you can compare the two side by side:

```sql
SELECT
  order_id,
  region,
  revenue
FROM orders
WHERE region IN ('East', 'West')
  AND revenue > 4000
ORDER BY revenue DESC;
```

If your data already lives in a warehouse, meaning a company database built for reporting, prefer this SQL and skip the download. If you already have a file on your computer, the pandas version is the right tool, as the first post in this series explained.

## Empty results are information

When a filter returns zero rows, do not assume the business has no matching activity. Check the boring causes first, because they are far more common than a real gap:

```python
# Quick diagnostics when a filter looks "too empty"
print(orders["region"].unique())
print(orders["revenue"].min(), orders["revenue"].max())
print(orders.shape)
print(orders[orders["region"] == "East"].shape)
```

Print the unique values and the smallest and largest numbers before you rewrite the whole notebook (a document that mixes code, results, and notes). Most “pandas is broken” moments turn out to be “my assumption about the data was wrong,” which is normal analytics work and not a personal failure.

---

Full explanation: [Selecting, filtering, and sorting in pandas](https://analyticsmadesimple.com/tutorials/pandas-select-filter-sort/)
